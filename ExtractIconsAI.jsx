// ExtractIconsAI.jsx  (v4)
// ========================
// Extracts every icon in the active Illustrator artboard as a separate SVG file.
//   1. Collects all leaf objects inside the active artboard (skips background-size objects).
//   2. Groups nearby objects into icons (proximity clustering).
//   3. For each icon: duplicates its objects into a temporary document sized to the icon,
//      exports that document as SVG, then closes it without saving.
//   4. Writes export_log.txt in the output folder with per-icon results and the
//      failing stage (ADD / DUPLICATE / COPY / PASTE / EXPORT) on errors.
// The source document is not modified (except selection/layer lock state).
// Usage: File > Scripts > Other Script... and choose this file.
// Optional: select a group/object first to limit extraction to that selection.
// Requires: Adobe Illustrator CS6 or newer.

(function () {
    if (app.documents.length === 0) {
        alert("No document is open.");
        return;
    }
    var srcDoc = app.activeDocument;

    function activateDoc(d) {
        try { d.activate(); return; } catch (e1) {}
        try { app.activeDocument = d; } catch (e2) {}
    }
    function boundsOf(item) {
        // Illustrator returns [left, top, right, bottom] (top > bottom).
        // Normalize to canonical [xmin, ymin, xmax, ymax].
        try {
            var b = item.geometricBounds;
            if (!b || b.length < 4) return null;
            return [Math.min(b[0], b[2]), Math.min(b[1], b[3]), Math.max(b[0], b[2]), Math.max(b[1], b[3])];
        } catch (e) { return null; }
    }
    function collectLeaves(item, arr) {
        if (item.typename === "GroupItem") {
            for (var i = 0; i < item.pageItems.length; i++) collectLeaves(item.pageItems[i], arr);
        } else {
            arr.push(item);
        }
    }
    function area(b) { return (b[2] - b[0]) * (b[3] - b[1]); }
    function center(b) { return [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2]; }
    function intersects(b1, b2) {
        return !(b1[2] < b2[0] || b2[2] < b1[0] || b1[3] < b2[1] || b2[3] < b1[1]);
    }
    function unionBounds(list) {
        var u = null;
        for (var i = 0; i < list.length; i++) {
            var b = list[i];
            if (!u) u = [b[0], b[1], b[2], b[3]];
            else {
                if (b[0] < u[0]) u[0] = b[0];
                if (b[1] < u[1]) u[1] = b[1];
                if (b[2] > u[2]) u[2] = b[2];
                if (b[3] > u[3]) u[3] = b[3];
            }
        }
        return u;
    }
    function numStr(n, w) {
        var s = "" + n;
        while (s.length < w) s = "0" + s;
        return s;
    }

    for (var li = 0; li < srcDoc.layers.length; li++) {
        srcDoc.layers[li].locked = false;
        srcDoc.layers[li].visible = true;
    }

    var abIdx = srcDoc.artboards.getActiveArtboardIndex();
    var abRect = srcDoc.artboards[abIdx].artboardRect; // [xmin, ymax, xmax, ymin]
    var abW = abRect[2] - abRect[0];
    var abH = Math.abs(abRect[1] - abRect[3]);
    var abL = abRect[0], abR = abRect[2], abB = abRect[3], abT = abRect[1];

    var usingSelection = (srcDoc.selection && srcDoc.selection.length > 0);
    var roots = [];
    if (usingSelection) {
        for (var s = 0; s < srcDoc.selection.length; s++) roots.push(srcDoc.selection[s]);
    } else {
        for (var p = 0; p < srcDoc.pageItems.length; p++) roots.push(srcDoc.pageItems[p]);
    }
    var leaves = [];
    for (var r = 0; r < roots.length; r++) collectLeaves(roots[r], leaves);

    var items = [];
    var skipNoBounds = 0, skipOutside = 0, skipHuge = 0;
    for (var k = 0; k < leaves.length; k++) {
        var b = boundsOf(leaves[k]);
        if (!b) { skipNoBounds++; continue; }
        var w = b[2] - b[0], h = b[3] - b[1];
        if (w <= 0 || h <= 0) { skipNoBounds++; continue; }
        var c = center(b);
        if (c[0] < abL - 2 || c[0] > abR + 2 || c[1] < abB - 2 || c[1] > abT + 2) { skipOutside++; continue; }
        if (w > abW * 0.6 || h > abH * 0.6) { skipHuge++; continue; }
        items.push({ item: leaves[k], bounds: b, area: area(b) });
    }
    if (items.length === 0) {
        alert("No usable objects found.\n" +
              "Leaves collected: " + leaves.length + "\n" +
              "Skipped (no bounds): " + skipNoBounds + "\n" +
              "Skipped (outside active artboard): " + skipOutside + "\n" +
              "Skipped (huge/background): " + skipHuge + "\n" +
              "Active artboard rect: " + abL + "," + abB + " -> " + abR + "," + abT + "\n\n" +
              "Tip: click the artboard containing your icons to make it active,\n" +
              "or select the icons group before running the script.");
        return;
    }

    // ---------- cluster items into icons ----------
    for (var qi = 0; qi < items.length; qi++) items[qi].key = "k" + qi;
    var sorted = items.slice(0);
    sorted.sort(function (a, b) { return b.area - a.area; });
    var used = {};
    var clusters = [];
    for (var si = 0; si < sorted.length; si++) {
        var seed = sorted[si];
        if (used[seed.key]) continue;
        used[seed.key] = true;
        var members = [seed];
        var bb = [seed.bounds[0], seed.bounds[1], seed.bounds[2], seed.bounds[3]];
        for (var pass = 0; pass < 2; pass++) {
            var padC = Math.max(4, (bb[2] - bb[0]) * 0.22, (bb[3] - bb[1]) * 0.22);
            var exp = [bb[0] - padC, bb[1] - padC, bb[2] + padC, bb[3] + padC];
            var exp2 = [bb[0] - 2, bb[1] - 2, bb[2] + 2, bb[3] + 2];
            var changed = false;
            for (var m = 0; m < items.length; m++) {
                var it = items[m];
                if (used[it.key]) continue;
                var cc = center(it.bounds);
                if (cc[0] >= exp[0] && cc[0] <= exp[2] && cc[1] >= exp[1] && cc[1] <= exp[3] && intersects(it.bounds, exp2)) {
                    members.push(it);
                    used[it.key] = true;
                    bb = unionBounds([bb, it.bounds]);
                    changed = true;
                }
            }
            if (!changed) break;
        }
        clusters.push({ bounds: bb, members: members });
    }

    if (clusters.length > 1) {
        var hs = [];
        for (var ci = 0; ci < clusters.length; ci++) {
            var cb = clusters[ci].bounds;
            hs.push(cb[3] - cb[1]);
        }
        hs.sort(function (a, b2) { return a - b2; });
        var medH = hs[Math.floor(hs.length / 2)] || 20;
        clusters.sort(function (a, b2) {
            var at = a.bounds[3], bt = b2.bounds[3];
            if (Math.abs(at - bt) > medH * 0.6) return bt - at;
            return a.bounds[0] - b2.bounds[0];
        });
    }

    if (!confirm("Found " + clusters.length + " icons." + (usingSelection ? " (from current selection)" : " (whole active artboard)") +
                 "\nExport each icon as a separate SVG?\n\nMake sure a backup copy of this file exists first.")) return;

    var outFolder = Folder.selectDialog("Choose the folder to save the SVG icons into");
    if (!outFolder) return;

    var logFile = new File(outFolder.fsName + "/export_log.txt");
    logFile.encoding = "UTF-8";
    var logOpen = logFile.open("w");
    function logLine(s) {
        if (logOpen) { logFile.writeln(s); }
        $.writeln(s);
    }
    logLine("ExtractIconsAI v4 log");
    logLine("Icons found: " + clusters.length + " | leaves: " + leaves.length +
            " | skipped no-bounds: " + skipNoBounds + " outside: " + skipOutside + " huge: " + skipHuge);
    logLine("Selection mode: " + usingSelection);
    logLine("Illustrator version: " + app.version);

    var padPt = 2;
    var ok = 0, fail = 0;
    var useDuplicate = null; // null = untested, true/false decided on first icon

    function makeSvgOptions() {
        var opts = new ExportOptionsSVG();
        try { opts.embedRasterImages = true; } catch (e1) {}
        try { opts.fontType = SVGFontType.OUTLINE; } catch (e2) {}
        try { opts.cssProperties = SVGCSSPropertyLocation.ENTITIES; } catch (e3) {}
        try { opts.documentEncoding = SVGDocumentEncoding.UTF8; } catch (e4) {}
        return opts;
    }

    for (var ci2 = 0; ci2 < clusters.length; ci2++) {
        var cl = clusters[ci2];
        var cw = Math.max((cl.bounds[2] - cl.bounds[0]) + padPt * 2, 2);
        var ch = Math.max((cl.bounds[3] - cl.bounds[1]) + padPt * 2, 2);
        var fname = "icon_" + numStr(ci2 + 1, 3) + ".svg";
        var file = new File(outFolder.fsName + "/" + fname);
        var tmp = null;
        var stage = "ADD";
        try {
            try {
                tmp = app.documents.add(DocumentColorSpace.RGB, cw, ch);
            } catch (eAdd1) {
                tmp = app.documents.add(DocumentColorSpace.RGB);
                try { tmp.artboards[0].artboardRect = [0, ch, cw, 0]; } catch (eAdd2) {}
            }
            var moved = [];

            if (useDuplicate !== false) {
                stage = "DUPLICATE";
                var dupOk = true;
                for (var mi = 0; mi < cl.members.length; mi++) {
                    var dup = null;
                    try { dup = cl.members[mi].item.duplicate(tmp); } catch (eDup) { dupOk = false; break; }
                    if (dup) moved.push(dup);
                }
                if (dupOk && tmp.pageItems.length > 0) {
                    useDuplicate = true;
                    moved = [];
                    for (var q2 = 0; q2 < tmp.pageItems.length; q2++) moved.push(tmp.pageItems[q2]);
                } else {
                    // duplicate() ignored the target (copies landed in source doc): remove them, fall back
                    for (var q3 = 0; q3 < moved.length; q3++) {
                        try { moved[q3].remove(); } catch (eRm) {}
                    }
                    moved = [];
                    useDuplicate = false;
                }
            }

            if (useDuplicate === false) {
                stage = "COPY";
                activateDoc(srcDoc);
                var selItems = [];
                for (var mj = 0; mj < cl.members.length; mj++) selItems.push(cl.members[mj].item);
                try { srcDoc.selection = selItems; } catch (eS1) {
                    try { srcDoc.selection = null; } catch (eS2) {}
                    for (var mj2 = 0; mj2 < selItems.length; mj2++) {
                        try { selItems[mj2].selected = true; } catch (eS3) {}
                    }
                }
                app.copy();
                stage = "PASTE";
                activateDoc(tmp);
                tmp.paste();
                for (var pk2 = 0; pk2 < tmp.pageItems.length; pk2++) moved.push(tmp.pageItems[pk2]);
            }

            if (moved.length === 0) throw new Error("No objects were transferred to the temporary document");

            stage = "TRANSLATE";
            var pb = [];
            for (var pj = 0; pj < moved.length; pj++) {
                var bb2 = boundsOf(moved[pj]);
                if (bb2) pb.push(bb2);
            }
            var ub = unionBounds(pb);
            if (!ub) throw new Error("Transferred objects have no bounds");
            var dx = padPt - ub[0];
            var dy = (ch - padPt) - ub[3]; // ub[3] = top (ymax, normalized bounds)
            for (var pk = 0; pk < moved.length; pk++) {
                try { moved[pk].translate(dx, dy); } catch (eF) {}
            }

            stage = "EXPORT";
            tmp.exportFile(file, ExportType.SVG, makeSvgOptions());
            tmp.close(SaveOptions.DONOTSAVECHANGES);
            tmp = null;

            if (file.exists && file.length > 50) {
                ok++;
                logLine("OK  " + fname + " (" + file.length + " bytes, method=" + (useDuplicate ? "duplicate" : "copypaste") + ")");
            } else {
                fail++;
                logLine("FAIL(no file) " + fname + " stage=EXPORT exists=" + file.exists + " method=" + (useDuplicate ? "duplicate" : "copypaste"));
            }
        } catch (err) {
            fail++;
            logLine("FAIL " + fname + " STAGE=" + stage + " ERROR: " + err + " (line " + (err.line || "?") + ", method=" + (useDuplicate ? "duplicate" : "copypaste") + ")");
            if (tmp) { try { tmp.close(SaveOptions.DONOTSAVECHANGES); } catch (eG) {} }
            activateDoc(srcDoc);
            if (ci2 === 0) {
                // Abort on first-icon failure: the stage above tells exactly what to fix.
                if (logOpen) { logFile.writeln("ABORTED after first icon failure at stage " + stage); logFile.close(); logOpen = false; }
                try { srcDoc.selection = null; } catch (eJ) {}
                alert("Export stopped at the first icon.\nStage: " + stage + "\nError: " + err +
                      "\n\nThe full details are in export_log.txt in the output folder.\nPlease send me that log file content.");
                return;
            }
        }
    }

    if (logOpen) { logFile.close(); }
    try { srcDoc.selection = null; } catch (eI) {}
    alert("Done.\nExported: " + ok + "\nFailed: " + fail +
          "\nFolder: " + outFolder.fsName +
          "\nLog: export_log.txt in that folder" +
          (fail > 0 ? "\nPlease check the log file for error details." : ""));
})();
