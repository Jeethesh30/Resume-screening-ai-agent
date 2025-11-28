document.addEventListener('DOMContentLoaded', function() {
    var form = document.getElementById('uploadForm');
    var spinner = document.getElementById('spinner');
    if (form && spinner) {
        form.addEventListener('submit', function() {
            spinner.style.display = 'block';
        });
    }
});