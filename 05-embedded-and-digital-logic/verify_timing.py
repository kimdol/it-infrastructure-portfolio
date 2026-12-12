import unittest


class AvrTimingTests(unittest.TestCase):
    # Normal asynchronous mode, with no double-speed setting.
    def test_uart_normal_speed(self) -> None:
        clock_hz = 16_000_000
        for ubrr, target, expected in [(103, 9600, 0.16), (8, 115200, -3.55)]:
            with self.subTest(ubrr=ubrr):
                actual = clock_hz / (16 * (ubrr + 1))
                error_pct = (actual / target - 1) * 100
                self.assertAlmostEqual(error_pct, expected, places=2)

    def test_timer_prescaler_and_echo_round_trip(self) -> None:
        clock_hz = 16_000_000
        ticks = 1500
        prescaler = 64
        sound_speed_m_s = 340

        seconds_per_tick = prescaler / clock_hz
        round_trip_s = ticks * seconds_per_tick
        self.assertAlmostEqual(seconds_per_tick * 1e6, 4.0)
        self.assertAlmostEqual(round_trip_s * 1e6, 6000.0)
        self.assertAlmostEqual(round_trip_s * sound_speed_m_s / 2, 1.02)


if __name__ == "__main__":
    unittest.main(verbosity=2)
