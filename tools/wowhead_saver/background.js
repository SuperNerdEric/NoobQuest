// Clicking the toolbar icon opens the control page in a tab (a popup would close mid-run).
chrome.action.onClicked.addListener(() => {
  chrome.tabs.create({ url: chrome.runtime.getURL("control.html") });
});
