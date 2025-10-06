// AI Academic Assistant - Main JavaScript

$(document).ready(function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Initialize popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });

    // Add fade-in animation to cards
    $('.card').addClass('fade-in');

    // Smooth scrolling for anchor links
    $('a[href^="#"]').on('click', function(event) {
        var target = $(this.getAttribute('href'));
        if (target.length) {
            event.preventDefault();
            $('html, body').stop().animate({
                scrollTop: target.offset().top - 70
            }, 1000);
        }
    });

    // Auto-hide alerts after 5 seconds
    setTimeout(function() {
        $('.alert').fadeOut('slow');
    }, 5000);

    // Add loading states to buttons
    $('form').on('submit', function() {
        var submitBtn = $(this).find('button[type="submit"]');
        if (submitBtn.length) {
            submitBtn.prop('disabled', true);
            var originalText = submitBtn.html();
            submitBtn.html('<i class="fas fa-spinner fa-spin me-2"></i>Processing...');
            
            // Re-enable button after 10 seconds as fallback
            setTimeout(function() {
                submitBtn.prop('disabled', false);
                submitBtn.html(originalText);
            }, 10000);
        }
    });

    // File drag and drop functionality
    setupFileDragDrop();

    // Add click animations to buttons
    $('.btn').on('click', function() {
        $(this).addClass('btn-clicked');
        setTimeout(() => {
            $(this).removeClass('btn-clicked');
        }, 200);
    });
});

// File drag and drop setup
function setupFileDragDrop() {
    const uploadArea = $('.upload-area');
    const fileInput = $('#pdfFile');

    if (uploadArea.length && fileInput.length) {
        uploadArea.on('click', function() {
            fileInput.click();
        });

        uploadArea.on('dragover', function(e) {
            e.preventDefault();
            $(this).addClass('dragover');
        });

        uploadArea.on('dragleave', function(e) {
            e.preventDefault();
            $(this).removeClass('dragover');
        });

        uploadArea.on('drop', function(e) {
            e.preventDefault();
            $(this).removeClass('dragover');
            
            const files = e.originalEvent.dataTransfer.files;
            if (files.length > 0) {
                fileInput[0].files = files;
                fileInput.trigger('change');
            }
        });

        fileInput.on('change', function() {
            const fileName = this.files[0]?.name;
            if (fileName) {
                uploadArea.find('.upload-text').text(`Selected: ${fileName}`);
            }
        });
    }
}

// Utility functions
function showNotification(message, type = 'info') {
    const alertClass = type === 'error' ? 'alert-danger' : 
                      type === 'success' ? 'alert-success' : 
                      type === 'warning' ? 'alert-warning' : 'alert-info';
    
    const notification = $(`
        <div class="alert ${alertClass} alert-dismissible fade show position-fixed" 
             style="top: 20px; right: 20px; z-index: 9999; min-width: 300px;">
            <i class="fas fa-${type === 'error' ? 'exclamation-triangle' : 
                               type === 'success' ? 'check-circle' : 
                               type === 'warning' ? 'exclamation-circle' : 'info-circle'} me-2"></i>
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `);
    
    $('body').append(notification);
    
    // Auto-remove after 5 seconds
    setTimeout(function() {
        notification.alert('close');
    }, 5000);
}

function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString() + ' ' + date.toLocaleTimeString();
}

// API helper functions
function makeAPICall(url, method = 'GET', data = null) {
    return $.ajax({
        url: url,
        method: method,
        contentType: 'application/json',
        data: data ? JSON.stringify(data) : null
    });
}

// Form validation
function validateForm(formId) {
    const form = $(`#${formId}`);
    let isValid = true;
    
    form.find('[required]').each(function() {
        const field = $(this);
        const value = field.val().trim();
        
        if (!value) {
            field.addClass('is-invalid');
            isValid = false;
        } else {
            field.removeClass('is-invalid');
        }
    });
    
    return isValid;
}

// Clear form validation
function clearFormValidation(formId) {
    $(`#${formId} .is-invalid`).removeClass('is-invalid');
}

// Loading state management
function setLoadingState(element, isLoading) {
    const $element = $(element);
    
    if (isLoading) {
        $element.prop('disabled', true);
        const originalText = $element.html();
        $element.data('original-text', originalText);
        $element.html('<i class="fas fa-spinner fa-spin me-2"></i>Loading...');
    } else {
        $element.prop('disabled', false);
        const originalText = $element.data('original-text');
        if (originalText) {
            $element.html(originalText);
        }
    }
}

// Copy to clipboard functionality
function copyToClipboard(text) {
    if (navigator.clipboard) {
        navigator.clipboard.writeText(text).then(function() {
            showNotification('Copied to clipboard!', 'success');
        });
    } else {
        // Fallback for older browsers
        const textArea = document.createElement('textarea');
        textArea.value = text;
        document.body.appendChild(textArea);
        textArea.select();
        document.execCommand('copy');
        document.body.removeChild(textArea);
        showNotification('Copied to clipboard!', 'success');
    }
}

// Download file functionality
function downloadFile(url, filename) {
    const link = document.createElement('a');
    link.href = url;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
}

// Search functionality
function searchFiles(query) {
    $('.file-item').each(function() {
        const $item = $(this);
        const text = $item.text().toLowerCase();
        const matches = text.includes(query.toLowerCase());
        $item.toggle(matches);
    });
}

// Sort functionality
function sortFiles(criteria) {
    const container = $('.files-container');
    const items = container.find('.file-item').toArray();
    
    items.sort(function(a, b) {
        const $a = $(a);
        const $b = $(b);
        
        switch(criteria) {
            case 'name':
                return $a.find('.file-name').text().localeCompare($b.find('.file-name').text());
            case 'date':
                return new Date($b.find('.file-date').text()) - new Date($a.find('.file-date').text());
            case 'size':
                return parseInt($b.find('.file-size').text()) - parseInt($a.find('.file-size').text());
            default:
                return 0;
        }
    });
    
    container.empty().append(items);
}

// Export functions to global scope
window.AIAA = {
    showNotification,
    formatFileSize,
    formatDate,
    makeAPICall,
    validateForm,
    clearFormValidation,
    setLoadingState,
    copyToClipboard,
    downloadFile,
    searchFiles,
    sortFiles
};