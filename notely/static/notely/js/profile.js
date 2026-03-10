const imageInput = document.getElementById('id_image');
const fileChosen = document.getElementById('file-chosen');
const profileForm = document.getElementById('profile-form');
const saveBtn = document.getElementById('save-btn');

if (imageInput && fileChosen) {
    imageInput.addEventListener('change', function(){
        if (this.files && this.files.length > 0) {
            const file = this.files[0];
            fileChosen.textContent = file.name;
            
            // Validate file size (max 5MB)
            const maxSize = 5 * 1024 * 1024;
            if (file.size > maxSize) {
                fileChosen.textContent = 'File too large (max 5MB)';
                fileChosen.style.color = 'red';
                this.value = '';
                return;
            }
            
            // Validate file type
            const validTypes = ['image/jpeg', 'image/png', 'image/gif', 'image/webp'];
            if (!validTypes.includes(file.type)) {
                fileChosen.textContent = 'Invalid file type. Use JPG, PNG, GIF, or WebP';
                fileChosen.style.color = 'red';
                this.value = '';
                return;
            }
            
            fileChosen.style.color = 'green';
        }
    });
}

// Add form submission handler for better UX
if (profileForm && saveBtn) {
    profileForm.addEventListener('submit', function(e) {
        if (!imageInput.files || imageInput.files.length === 0) {
            // Allow submission even without file selected (user might cancel)
            return true;
        }
        // Form submission will proceed normally
    });
}
