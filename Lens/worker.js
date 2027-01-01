chrome.action.onClicked.addListener(async ({ id }) => {
  try {
    await chrome.scripting.executeScript({
      target: { tabId: id },
      files: ["lens.js"],
    });
    await chrome.action.setBadgeText({ tabId: id, text: "" });
  } catch {
    await chrome.action.setBadgeText({ tabId: id, text: "!" });
    await chrome.action.setTitle({
      tabId: id,
      title: "Lens needs a regular web page with site access",
    });
  }
});
chrome.runtime.onMessage.addListener((msg, sender, reply) => {
  if (msg.openStudio && sender.tab && sender.id === chrome.runtime.id) {
    const key = crypto.randomUUID();
    chrome.storage.session
      .set({ [key]: { source: msg.source, goal: msg.goal } })
      .then(() =>
        chrome.tabs.create({
          url: chrome.runtime.getURL("studio.html") + "#" + key,
        }),
      )
      .then(() => reply(true));
    return true;
  }
});
const trailKey = (id) => "trail-" + id;
chrome.runtime.onMessage.addListener((msg, sender, reply) => {
  if (
    !sender.tab ||
    sender.id !== chrome.runtime.id ||
    msg.follow === undefined
  )
    return;
  const key = trailKey(sender.tab.id);
  const save = msg.follow
    ? chrome.storage.session.set({
        [key]: {
          origin: sender.origin,
          goal: String(msg.follow).slice(0, 160),
          until: Date.now() + 600000,
          left: 4,
        },
      })
    : chrome.storage.session.remove(key);
  save.then(() => reply(true));
  return true;
});
chrome.tabs.onRemoved.addListener((id) =>
  chrome.storage.session.remove(trailKey(id)),
);
chrome.tabs.onUpdated.addListener(async (id, change, tab) => {
  if (change.status !== "complete") return;
  const key = trailKey(id),
    trail = (await chrome.storage.session.get(key))[key];
  if (!trail) return;
  if (
    !tab.url ||
    new URL(tab.url).origin !== trail.origin ||
    Date.now() > trail.until ||
    !trail.left
  )
    return chrome.storage.session.remove(key);
  try {
    const [{ result }] = await chrome.scripting.executeScript({
      target: { tabId: id },
      func: (goal, origin) => {
        if (location.origin !== origin || globalThis.closeLens) return false;
        globalThis.resumeLens = goal;
        return true;
      },
      args: [trail.goal, trail.origin],
    });
    if (!result) return;
    await chrome.storage.session.set({
      [key]: { ...trail, left: trail.left - 1 },
    });
    await chrome.scripting.executeScript({
      target: { tabId: id },
      files: ["lens.js"],
    });
  } catch {
    await chrome.storage.session.remove(key);
  }
});

importScripts("colab.js");
chrome.runtime.onMessage.addListener((msg, sender, reply) => {
  if (
    msg.kind !== "lens-colab" ||
    sender.id !== chrome.runtime.id ||
    !sender.tab ||
    sender.frameId !== 0 ||
    sender.origin !== "https://colab.research.google.com" ||
    !/^lens[0-9a-f-]{36}$/.test(msg.mark)
  )
    return;
  chrome.scripting
    .executeScript({
      target: { tabId: sender.tab.id },
      world: "MAIN",
      func: colabOperation,
      args: [msg.mark, msg.expected, msg.replacement, msg.identity],
    })
    .then(
      ([r]) => reply(r?.result || { error: "Could not access this editor." }),
      () =>
        reply({
          error: "Chrome could not reach the editor. Refresh and retry.",
        }),
    );
  return true;
});
