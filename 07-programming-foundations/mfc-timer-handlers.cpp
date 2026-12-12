// CTimer2Dlg handlers from the timer lab. Compile inside the MFC dialog
// project with its message map and nTimer, m_Text, and m_InText members.
#include "stdafx.h"
#include "Timer2Dlg.h"

void CTimer2Dlg::OnClickedBrotate()
{
    UpdateData(TRUE);
    m_Text = _T("     ") + m_InText;
    nTimer = SetTimer(1, 500, nullptr);
    UpdateData(FALSE);
}

void CTimer2Dlg::OnClickedB2()
{
    if (nTimer != 0) {
        KillTimer(nTimer);
        nTimer = 0;
    }
}

void CTimer2Dlg::OnTimer(UINT_PTR timerId)
{
    if (timerId == nTimer && !m_Text.IsEmpty()) {
        const CString last = m_Text.Right(1);
        m_Text = last + m_Text.Left(m_Text.GetLength() - 1);
        UpdateData(FALSE);
    }
    CDialogEx::OnTimer(timerId);
}
