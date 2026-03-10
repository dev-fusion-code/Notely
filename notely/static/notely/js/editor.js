
document.addEventListener('DOMContentLoaded', function () {
    const editor = document.getElementById('rich-editor');
    const textarea = document.getElementById('note-content');
    if (!editor || !textarea) return;

    editor.addEventListener('input', function () {
        textarea.value = editor.innerHTML;
    });

    document.querySelectorAll('.editor-toolbar button').forEach(btn => {
        btn.addEventListener('mousedown', function (e) {
            e.preventDefault();
            const cmd = btn.dataset.cmd;
            const arg = btn.dataset.arg || null;
            if (cmd) {
                if (arg) {
                    document.execCommand(cmd, false, arg);
                } else {
                    document.execCommand(cmd, false, null);
                }
                editor.dispatchEvent(new Event('input'));
            }
        });
    });
});
