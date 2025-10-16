// main.js
function loadForm() {
    let btn = $(this);
    $.ajax({
        url: btn.attr("data-url"),
        type: 'get',
        dataType: 'json',
        beforeSend: function() {
            $("#modal-task .modal-content").html("");
            $("#modal-task").modal("show");
        },
        success: function(data) {
            $("#modal-task .modal-content").html(data.html_form);
        }
    });
}

function saveForm() {
    let form = $(this);
    $.ajax({
        url: form.attr("action"),
        data: form.serialize(),
        type: form.attr("method"),
        dataType: 'json',
        success: function(data) {
            if (data.form_is_valid) {
                $("#task-table tbody").html(data.html_task_list); // ensure your list is rendered here
                $("#modal-task").modal("hide");
                
            } else {
                $("#modal-task .modal-content").html(data.html_form);
            }
        }
    });
    return false;
}

// Binding events
$(document).on("click", ".js-create-task", loadForm);
$(document).on("click", ".js-update-task", loadForm);
$(document).on("click", ".js-delete-task", loadForm);

$(document).on("submit", ".js-task-create-form", saveForm);
$(document).on("submit", ".js-task-update-form", saveForm);
$(document).on("submit", ".js-task-delete-form", saveForm);
