from dataclasses import dataclass
import math
import unittest


LIGHT_SPEED_MM_S = 3e11  # Approximation used in the original worksheet.


@dataclass(frozen=True)
class PatchDimensions:
    width_mm: float
    length_mm: float
    effective_permittivity: float
    fringe_mm: float


def patch_dimensions(
    frequency_ghz: float, relative_permittivity: float, substrate_mm: float
) -> PatchDimensions:
    if (
        not all(map(math.isfinite, (frequency_ghz, relative_permittivity, substrate_mm)))
        or frequency_ghz <= 0
        or relative_permittivity < 1
        or substrate_mm <= 0
    ):
        raise ValueError("Expected positive frequency and thickness, and permittivity >= 1.")

    frequency_hz = frequency_ghz * 1e9
    width_mm = LIGHT_SPEED_MM_S / (2 * frequency_hz) * math.sqrt(
        2 / (relative_permittivity + 1)
    )
    width_to_height = width_mm / substrate_mm
    if width_to_height < 1:
        raise ValueError("The worksheet approximation assumes width >= substrate thickness.")

    effective = (relative_permittivity + 1) / 2 + (
        (relative_permittivity - 1) / 2 / math.sqrt(1 + 12 / width_to_height)
    )
    fringe_mm = 0.412 * substrate_mm * (
        (effective + 0.3) * (width_to_height + 0.264)
        / ((effective - 0.258) * (width_to_height + 0.8))
    )
    length_mm = LIGHT_SPEED_MM_S / (2 * frequency_hz * math.sqrt(effective)) - 2 * fringe_mm
    if length_mm <= 0:
        raise ValueError("The inputs produce a nonpositive physical length.")

    return PatchDimensions(width_mm, length_mm, effective, fringe_mm)


def dipole_field(angle_deg: float) -> float:
    if not 0 <= angle_deg <= 180:
        raise ValueError("Angle must be between 0 and 180 degrees.")
    if angle_deg in (0, 180):
        return 0.0

    theta = math.radians(min(angle_deg, 180 - angle_deg))
    # Equivalent to cos((pi/2)*cos(theta)) / sin(theta), with less
    # cancellation near the antenna axis.
    numerator = math.sin(math.pi * math.sin(theta / 2) ** 2)
    return numerator / math.sin(theta)


class AntennaModelTests(unittest.TestCase):
    def test_patch_matches_final_worksheet(self) -> None:
        patch = patch_dimensions(10.5, 4.2, 0.508)
        self.assertAlmostEqual(patch.width_mm, 8.85962, places=5)
        self.assertAlmostEqual(patch.length_mm, 6.82852, places=5)
        self.assertAlmostEqual(patch.effective_permittivity, 3.83147, places=5)
        self.assertAlmostEqual(patch.fringe_mm, 0.23487, places=5)

    def test_patch_rejects_invalid_inputs(self) -> None:
        for inputs in [(0, 4.2, 0.508), (10.5, 0.8, 0.508), (10.5, 4.2, 0)]:
            with self.subTest(inputs=inputs), self.assertRaises(ValueError):
                patch_dimensions(*inputs)

    def test_dipole_matches_worksheet_and_axis_limits(self) -> None:
        self.assertAlmostEqual(dipole_field(30), 0.41779, places=5)
        self.assertEqual(dipole_field(0), 0)
        self.assertAlmostEqual(dipole_field(90), 1)
        self.assertEqual(dipole_field(180), 0)

    def test_dipole_is_symmetric(self) -> None:
        for angle in (1, 5, 30, 48, 70, 89):
            with self.subTest(angle=angle):
                self.assertAlmostEqual(dipole_field(angle), dipole_field(180 - angle))


if __name__ == "__main__":
    unittest.main(verbosity=2)
