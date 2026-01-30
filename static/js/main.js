document.addEventListener('DOMContentLoaded', function() {
    const file1Input = document.getElementById('file1');
    const file2Input = document.getElementById('file2');
    const file1Name = document.getElementById('file1-name');
    const file2Name = document.getElementById('file2-name');
    const compareBtn = document.getElementById('compare-btn');
    const loading = document.getElementById('loading');
    const results = document.getElementById('results');
    const error = document.getElementById('error');
    const tabBtns = document.querySelectorAll('.tab-btn');
    const tabPanes = document.querySelectorAll('.tab-pane');

    // File input handlers
    file1Input.addEventListener('change', function(e) {
        if (e.target.files.length > 0) {
            file1Name.textContent = e.target.files[0].name;
            file1Name.parentElement.parentElement.classList.add('file-selected');
        }
    });

    file2Input.addEventListener('change', function(e) {
        if (e.target.files.length > 0) {
            file2Name.textContent = e.target.files[0].name;
            file2Name.parentElement.parentElement.classList.add('file-selected');
        }
    });

    // Drag and drop handlers
    const uploadBoxes = document.querySelectorAll('.file-upload-box');
    uploadBoxes.forEach((box, index) => {
        const input = index === 0 ? file1Input : file2Input;
        const nameLabel = index === 0 ? file1Name : file2Name;

        box.addEventListener('dragover', function(e) {
            e.preventDefault();
            box.classList.add('dragover');
        });

        box.addEventListener('dragleave', function(e) {
            e.preventDefault();
            box.classList.remove('dragover');
        });

        box.addEventListener('drop', function(e) {
            e.preventDefault();
            box.classList.remove('dragover');
            
            if (e.dataTransfer.files.length > 0) {
                input.files = e.dataTransfer.files;
                nameLabel.textContent = e.dataTransfer.files[0].name;
                box.classList.add('file-selected');
            }
        });
    });

    // Tab switching
    tabBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            const targetTab = this.getAttribute('data-tab');
            
            tabBtns.forEach(b => b.classList.remove('active'));
            tabPanes.forEach(p => p.classList.remove('active'));
            
            this.classList.add('active');
            document.getElementById(`${targetTab}-tab`).classList.add('active');
        });
    });

    // Compare button handler
    compareBtn.addEventListener('click', async function() {
        if (!file1Input.files[0] || !file2Input.files[0]) {
            showError('Please select both files before comparing.');
            return;
        }

        const formData = new FormData();
        formData.append('file1', file1Input.files[0]);
        formData.append('file2', file2Input.files[0]);
        formData.append('mode', document.querySelector('input[name="mode"]:checked').value);

        loading.classList.remove('hidden');
        results.classList.add('hidden');
        error.classList.add('hidden');

        try {
            const response = await fetch('/compare', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || 'An error occurred');
            }

            displayResults(data);

        } catch (err) {
            showError(err.message);
        } finally {
            loading.classList.add('hidden');
        }
    });

    function displayResults(data) {
        const summary = document.getElementById('summary');
        if (data.identical) {
            summary.textContent = '✓ Files are identical';
            summary.className = 'summary identical';
        } else {
            summary.textContent = `⚠ Files differ (${data.num_differences} differences found)`;
            summary.className = 'summary different';
        }

        const mode = document.querySelector('input[name="mode"]:checked').value;

        if (mode === 'side_by_side') {
            displaySideBySide(data);
            // Switch to side-by-side tab
            document.querySelector('[data-tab="side-by-side"]').click();
        } else {
            displayDiff(data);
            // Switch to diff tab
            document.querySelector('[data-tab="diff"]').click();
        }

        results.classList.remove('hidden');
    }

    function displayDiff(data) {
        const diffContent = document.getElementById('diff-content');
        diffContent.innerHTML = '';

        data.diff.forEach(line => {
            const lineDiv = document.createElement('div');
            lineDiv.className = 'diff-line';
            lineDiv.textContent = line;

            if (line.startsWith('+') && !line.startsWith('+++')) {
                lineDiv.classList.add('added');
            } else if (line.startsWith('-') && !line.startsWith('---')) {
                lineDiv.classList.add('removed');
            } else if (line.startsWith('+++') || line.startsWith('---') || line.startsWith('@@')) {
                lineDiv.classList.add('header');
            } else if (line.startsWith(' ') || line.startsWith('?')) {
                lineDiv.classList.add('context');
            }

            diffContent.appendChild(lineDiv);
        });
    }

    function displaySideBySide(data) {
        const file1Content = document.getElementById('file1-content');
        const file2Content = document.getElementById('file2-content');
        
        file1Content.innerHTML = '';
        file2Content.innerHTML = '';

        // Display file contents with line numbers and highlighting
        data.file1_lines.forEach((line, index) => {
            const lineDiv = document.createElement('div');
            lineDiv.className = 'line';
            lineDiv.textContent = line.replace(/\n$/, '') || ' '; // Preserve empty lines
            file1Content.appendChild(lineDiv);
        });

        data.file2_lines.forEach((line, index) => {
            const lineDiv = document.createElement('div');
            lineDiv.className = 'line';
            lineDiv.textContent = line.replace(/\n$/, '') || ' '; // Preserve empty lines
            file2Content.appendChild(lineDiv);
        });

        // Highlight differences
        data.differences.forEach(diff => {
            if (diff.tag === 'replace' || diff.tag === 'delete') {
                for (let i = diff.file1_start; i < diff.file1_end; i++) {
                    const line = file1Content.children[i];
                    if (line) {
                        line.classList.add('removed');
                    }
                }
            }
            if (diff.tag === 'replace' || diff.tag === 'insert') {
                for (let i = diff.file2_start; i < diff.file2_end; i++) {
                    const line = file2Content.children[i];
                    if (line) {
                        line.classList.add('added');
                    }
                }
            }
        });

        // Synchronize scrolling between both panels (both vertical and horizontal)
        let isScrolling = false;
        
        file1Content.addEventListener('scroll', function() {
            if (!isScrolling) {
                isScrolling = true;
                file2Content.scrollTop = file1Content.scrollTop;
                file2Content.scrollLeft = file1Content.scrollLeft;
                setTimeout(() => { isScrolling = false; }, 10);
            }
        });

        file2Content.addEventListener('scroll', function() {
            if (!isScrolling) {
                isScrolling = true;
                file1Content.scrollTop = file2Content.scrollTop;
                file1Content.scrollLeft = file2Content.scrollLeft;
                setTimeout(() => { isScrolling = false; }, 10);
            }
        });
        
        // Ensure horizontal scrollbar is visible when needed
        // Force a reflow to ensure scrollbars are calculated correctly
        setTimeout(() => {
            file1Content.style.overflowX = 'auto';
            file2Content.style.overflowX = 'auto';
        }, 100);
    }

    function showError(message) {
        error.textContent = message;
        error.classList.remove('hidden');
        results.classList.add('hidden');
    }
});
