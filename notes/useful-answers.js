document.querySelectorAll('.copy-prompt').forEach((button) => {
  const prompt = document.getElementById(button.dataset.copyTarget);
  const status = button.closest('.prompt-card')?.querySelector('.copy-status');
  if (!prompt || !status) return;
  button.hidden = false;
  button.addEventListener('click', async () => {
    button.disabled = true;
    try {
      if (!navigator.clipboard?.writeText) throw new Error('Clipboard unavailable');
      await navigator.clipboard.writeText(prompt.textContent);
      status.textContent = 'Prompt copied.';
    } catch {
      const range = document.createRange();
      range.selectNodeContents(prompt);
      const selection = window.getSelection();
      if (selection) {
        selection.removeAllRanges();
        selection.addRange(range);
        status.textContent = 'Clipboard unavailable. Prompt selected; use your browser’s Copy command.';
      } else {
        status.textContent = 'Clipboard unavailable. Select the prompt text and copy it manually.';
      }
    } finally {
      button.disabled = false;
    }
  });
});
