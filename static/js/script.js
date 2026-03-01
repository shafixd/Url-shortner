/**
 * Copy the shortened URL to clipboard.
 */
function copyToClipboard() {
    const input = document.getElementById('shortened-url');
    const feedback = document.getElementById('copy-feedback');
    const btn = document.querySelector('.btn-copy');

    if (!input) return;

    navigator.clipboard.writeText(input.value).then(() => {
        if (feedback) {
            feedback.textContent = '✅ Copied to clipboard!';
            setTimeout(() => { feedback.textContent = ''; }, 3000);
        }
        if (btn) {
            const original = btn.textContent;
            btn.textContent = 'Copied!';
            setTimeout(() => { btn.textContent = original; }, 2000);
        }
    }).catch(() => {
        // Fallback for older browsers
        input.select();
        input.setSelectionRange(0, 99999);
        document.execCommand('copy');
        if (feedback) {
            feedback.textContent = '✅ Copied to clipboard!';
            setTimeout(() => { feedback.textContent = ''; }, 3000);
        }
    });
}

/**
 * Basic client-side URL validation before form submit.
 */
document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('shorten-form');
    if (!form) return;

    form.addEventListener('submit', (e) => {
        const urlInput = document.getElementById('original_url');
        const aliasInput = document.getElementById('custom_alias');

        if (!urlInput) return;

        const url = urlInput.value.trim();

        // Ensure URL has a scheme
        if (url && !url.startsWith('http://') && !url.startsWith('https://')) {
            e.preventDefault();
            urlInput.setCustomValidity('Please include http:// or https:// at the start of your URL.');
            urlInput.reportValidity();
            return;
        }
        urlInput.setCustomValidity('');

        // Validate alias format
        if (aliasInput) {
            const alias = aliasInput.value.trim();
            if (alias) {
                const aliasPattern = /^[a-zA-Z0-9_-]{3,20}$/;
                if (!aliasPattern.test(alias)) {
                    e.preventDefault();
                    aliasInput.setCustomValidity('Alias must be 3–20 characters: letters, numbers, hyphens, underscores only.');
                    aliasInput.reportValidity();
                    return;
                }
            }
            aliasInput.setCustomValidity('');
        }
    });

    // Auto-scroll to result card if present
    const resultCard = document.getElementById('result-card');
    if (resultCard) {
        resultCard.scrollIntoView({ behavior: 'smooth', block: 'center' });
    }
});
