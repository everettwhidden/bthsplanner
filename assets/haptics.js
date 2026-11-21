// small tap you can feel when opening/closing a sidebar.
// android has navigator.vibrate. ios safari doesn't, but since ios 18 flipping a
// switch-style checkbox gives a haptic tap, so we click a hidden one
(function () {
    function haptic() {
        if (navigator.vibrate) {
            navigator.vibrate(10);
            return;
        }
        var label = document.createElement("label");
        var input = document.createElement("input");
        input.type = "checkbox";
        input.setAttribute("switch", "");
        label.appendChild(input);
        label.style.display = "none";
        document.head.appendChild(label);
        label.click();
        label.remove();
    }

    // listen on the whole page so it works for buttons reflex adds later.
    // has to run right in the tap, ios ignores it if it happens after
    document.addEventListener("click", function (e) {
        if (e.target.closest(".sidebar-btn, .sidebar-backdrop")) {
            haptic();
        }
    }, true);
})();
