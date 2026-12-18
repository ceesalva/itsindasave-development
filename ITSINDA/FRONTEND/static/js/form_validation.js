document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("form[data-validate-form]").forEach(form => {
    form.addEventListener("submit", event => {
      if (!form.checkValidity()) {
        event.preventDefault();
        form.reportValidity();
      }
    });
  });
});
