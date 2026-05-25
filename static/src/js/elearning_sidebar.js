/** @odoo-module **/

import publicWidget from "@web/legacy/js/public/public_widget";

publicWidget.registry.labElearningFullscreenSidebar = publicWidget.Widget.extend({
    selector: ".o_wslides_fs_main",

    start() {
        const result = this._super(...arguments);
        this._boundSyncSidebar = this._syncSidebar.bind(this);
        this._observer = new MutationObserver(this._boundSyncSidebar);
        this._observer.observe(this.el, {
            attributes: true,
            childList: true,
            subtree: true,
        });
        window.addEventListener("resize", this._boundSyncSidebar);
        requestAnimationFrame(() => this._syncSidebar());
        setTimeout(() => this._syncSidebar(), 50);
        setTimeout(() => this._syncSidebar(), 250);
        return result;
    },

    destroy() {
        if (this._boundSyncSidebar) {
            window.removeEventListener("resize", this._boundSyncSidebar);
        }
        if (this._observer) {
            this._observer.disconnect();
        }
        return this._super(...arguments);
    },

    _syncSidebar() {
        const isDesktop = window.innerWidth >= 992;
        const $sidebar = this.$(".o_wslides_fs_sidebar");
        if (!$sidebar.length) {
            return;
        }
        const $toggle = this.$(".o_wslides_fs_toggle_sidebar");
        const $sections = this.$(".o_wslides_fs_sidebar_section_slides");
        const $headers = this.$("[data-bs-toggle='collapse']");

        if (isDesktop) {
            $sidebar.removeClass("o_wslides_fs_sidebar_hidden");
            $sidebar.attr("data-lab-force-open", "1");
            $toggle.addClass("active").attr("aria-pressed", "true");
            $sections.addClass("show").removeAttr("hidden");
            $headers.attr("aria-expanded", "true");
        }
    },
});
