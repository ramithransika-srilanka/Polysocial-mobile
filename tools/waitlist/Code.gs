// Saves each waitlist sign-up from truth.polysocial.cc as a row in this Google Sheet: Timestamp, Email.
function doPost(e) {
  const lock = LockService.getScriptLock();
  try {
    lock.waitLock(10000);
    const email = String((e && e.parameter && e.parameter.email) || '').trim();
    if (email.length > 120 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return answer({ result: 'error', message: 'A valid email is required' });

    const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
    if (sheet.getLastRow() === 0) sheet.appendRow(['Timestamp', 'Email']);
    // A leading apostrophe keeps text such as "=..." from running as a formula.
    sheet.appendRow([new Date(), /^[=+\-@]/.test(email) ? "'" + email : email]);
    return answer({ result: 'success' });
  } catch (error) {
    return answer({ result: 'error', message: String(error) });
  } finally {
    lock.releaseLock();
  }
}

function answer(data) {
  return ContentService.createTextOutput(JSON.stringify(data)).setMimeType(ContentService.MimeType.JSON);
}
