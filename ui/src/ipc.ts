export function ping(): Promise<string> {
  // WebChannel will inject window.nexuscli later.
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const api = (window as any).nexuscli;
  if (!api || !api.ping) {
    return Promise.resolve("no-bridge");
  }
  return Promise.resolve(api.ping());
}
