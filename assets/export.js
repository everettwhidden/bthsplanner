// download the plan grid as a png or pdf, called from the download menu.
// the two libraries live in assets/vendor/ and only load the first time someone exports
(() => {
    const loaded = {};
    const load = (src) => {
        loaded[src] ??= new Promise((resolve, reject) => {
            const s = document.createElement("script");
            s.src = src;
            s.onload = resolve;
            s.onerror = () => reject(new Error(`couldn't load ${src}`));
            document.head.appendChild(s);
        });
        return loaded[src];
    };

    // first real background color going up from an element, so the image matches light/dark mode
    const backgroundOf = (el) => {
        for (let e = el; e; e = e.parentElement) {
            const c = getComputedStyle(e).backgroundColor;
            if (c && c !== "transparent" && !c.startsWith("rgba(0, 0, 0, 0")) return c;
        }
        return "#ffffff";
    };

    const download = (href, filename) => {
        const a = document.createElement("a");
        a.href = href;
        a.download = filename;
        document.body.appendChild(a);
        a.click();
        a.remove();
    };

    // grid picture with a title on top
    const renderPlan = async (title) => {
        await load("/vendor/html-to-image.js");
        const grid = document.querySelector(".plan-grid");
        if (!grid) throw new Error("no plan on this page");

        const bg = backgroundOf(grid);
        const textColor = getComputedStyle(document.body).color;
        const scale = 2;   // sharper on retina screens and when printed

        // .exporting hides stuff that shouldn't be in the picture, see style.css
        document.documentElement.classList.add("exporting");
        let gridCanvas;
        try {
            // scrollWidth so columns cut off by the sideways scroll still make it in
            const width = grid.scrollWidth;
            const height = grid.scrollHeight;
            gridCanvas = await htmlToImage.toCanvas(grid, {
                width,
                height,
                pixelRatio: scale,
                backgroundColor: bg,
                style: { margin: "0", minWidth: `${width}px`, paddingRight: "0" },
                // leave out the "add course" slots
                filter: (node) => !(node.classList && node.classList.contains("open-slot")),
            });
        } finally {
            document.documentElement.classList.remove("exporting");
        }

        // new canvas with room for the title above the grid
        const pad = 32 * scale;
        const titleSize = 28 * scale;
        const subSize = 15 * scale;
        const top = pad + titleSize + 10 * scale + subSize + 24 * scale;

        const out = document.createElement("canvas");
        out.width = gridCanvas.width + pad * 2;
        out.height = gridCanvas.height + top + pad;
        const ctx = out.getContext("2d");
        ctx.fillStyle = bg;
        ctx.fillRect(0, 0, out.width, out.height);

        const font = getComputedStyle(document.body).fontFamily;
        ctx.fillStyle = textColor;
        ctx.textBaseline = "top";
        ctx.font = `700 ${titleSize}px ${font}`;
        ctx.fillText(title.heading, pad, pad);
        ctx.globalAlpha = 0.6;
        ctx.font = `500 ${subSize}px ${font}`;
        ctx.fillText(title.sub, pad, pad + titleSize + 10 * scale);
        ctx.globalAlpha = 1;

        ctx.drawImage(gridCanvas, pad, top);
        return out;
    };

    window.exportPlan = async (format, major) => {
        const title = {
            heading: "My Brooklyn Tech 4-year plan",
            sub: major ? `${major} major` : "",
        };
        try {
            const canvas = await renderPlan(title);

            if (format === "png") {
                download(canvas.toDataURL("image/png"), "brooklyn_tech_plan.png");
                return;
            }

            // pdf: the same picture, as big as it fits on a letter page.
            // page turns sideways if the picture is wider than tall
            await load("/vendor/jspdf.umd.min.js");
            const orientation = canvas.width > canvas.height ? "landscape" : "portrait";
            const pdf = new window.jspdf.jsPDF({ orientation, unit: "pt", format: "letter" });
            const pageW = pdf.internal.pageSize.getWidth();
            const pageH = pdf.internal.pageSize.getHeight();
            const margin = 24;
            const fit = Math.min((pageW - margin * 2) / canvas.width, (pageH - margin * 2) / canvas.height);
            const w = canvas.width * fit;
            const h = canvas.height * fit;
            // jpeg instead of png, the png version made a 12mb pdf
            pdf.addImage(canvas.toDataURL("image/jpeg", 0.92), "JPEG", (pageW - w) / 2, margin, w, h);
            pdf.save("brooklyn_tech_plan.pdf");
        } catch (err) {
            console.error("export failed", err);
            alert("Couldn't make the download, try again or use Excel.");
        }
    };
})();
