// Validation for form inputs
document.addEventListener('DOMContentLoaded', function() {
    const forms = document.querySelectorAll('form');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const nameInput = form.querySelector('input[name="name"]');
            const ageInput = form.querySelector('input[name="age"]');
            
            if (nameInput && nameInput.value.trim() === '') {
                e.preventDefault();
                alert('Please enter a name');
                nameInput.focus();
                return;
            }
            
            if (ageInput) {
                const age = parseInt(ageInput.value);
                if (isNaN(age) || age < 1 || age > 120) {
                    e.preventDefault();
                    alert('Please enter a valid age (1-120)');
                    ageInput.focus();
                    return;
                }
            }
        });
    });
});

function fetchUsersAPI() {
    fetch('/api/users')
        .then(response => response.json())
        .then(data => {
            console.log('Users from API:', data);
        })
        .catch(error => console.error('Error:', error));
}
