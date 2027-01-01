global.importScripts=()=>{};
const assert = require("node:assert/strict");
const listeners = [],
  state = {},
  calls = [];
let update;
global.chrome = {
  action: { onClicked: { addListener() {} } },
  runtime: {
    onMessage: {
      addListener(cb) {
        listeners.push(cb);
      },
    },
    id: "lens",
  },
  storage: {
    session: {
      async set(x) {
        Object.assign(state, x);
      },
      async get() {
        return state;
      },
      async remove(key) {
        delete state[key];
      },
    },
  },
  tabs: {
    onRemoved: { addListener() {} },
    onUpdated: {
      addListener(f) {
        update = f;
      },
    },
  },
  scripting: {
    async executeScript(args) {
      calls.push(args);
      return [{ result: true }];
    },
  },
};
require("./Lens/worker.js");
(async () => {
  const enable = () =>
    new Promise((resolve) =>
      listeners[1](
        { follow: "events" },
        { tab: { id: 3 }, origin: "https://test.example", id: "lens" },
        resolve,
      ),
    );
  await enable();
  for (let n = 0; n < 6; n++)
    await update(
      3,
      { status: "complete" },
      { url: "https://test.example/blog" },
    );
  assert.equal(calls.length, 8);
  await enable();
  await update(
    3,
    { status: "complete" },
    { url: "https://elsewhere.example/" },
  );
  assert.equal(calls.length, 8);
  assert.equal(Object.keys(state).length, 0);
  console.log("Follow limits and origin check passed");
})();
