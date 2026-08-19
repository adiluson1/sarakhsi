<template>
  <div class="adm">
    <slot />
  </div>
</template>

<!-- Стили не scoped: их используют все компоненты админки. Грузятся только
     вместе с этим макетом, на публичные страницы не попадают. -->
<style>
.adm{
  --adm-bg:#F4F6F5; --adm-card:#fff; --adm-line:#E2E7E4; --adm-ink:#132A21;
  --adm-muted:#6B7C74; --adm-accent:#12503A; --adm-gold:#C9A227; --adm-danger:#B3261E;
  min-height:100vh;background:var(--adm-bg);color:var(--adm-ink);
  font-family:var(--f-sans);font-size:15px;line-height:1.5;
}
.adm *{box-sizing:border-box}
.adm-shell{display:grid;grid-template-columns:236px 1fr;min-height:100vh}
@media (max-width:900px){.adm-shell{grid-template-columns:1fr}}

.adm-side{background:var(--adm-accent);color:#fff;padding:22px 16px;display:flex;flex-direction:column;gap:4px}
.adm-side h1{font-family:var(--f-display);font-size:22px;margin:0 0 4px;color:#fff}
.adm-side .sub{font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:rgba(255,255,255,.55);margin-bottom:20px}
.adm-side button{display:flex;justify-content:space-between;align-items:center;gap:8px;
  width:100%;text-align:left;padding:9px 12px;border-radius:9px;color:rgba(255,255,255,.8);font-size:14px}
.adm-side button:hover{background:rgba(255,255,255,.09);color:#fff}
.adm-side button.on{background:var(--adm-gold);color:#12200F;font-weight:600}
.adm-side .count{font-size:11px;opacity:.7;font-variant-numeric:tabular-nums}
.adm-side .spacer{flex:1}
.adm-side .exit{color:rgba(255,255,255,.6);font-size:13px}

.adm-main{padding:26px 28px 60px;min-width:0}
.adm-head{display:flex;align-items:baseline;gap:14px;flex-wrap:wrap;margin-bottom:18px}
.adm-head h2{font-family:var(--f-display);font-size:28px;margin:0}
.adm-head .note{color:var(--adm-muted);font-size:13px}

.adm-bar{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-bottom:16px}
.adm-input,.adm-select,.adm-area{
  width:100%;padding:9px 12px;border:1px solid var(--adm-line);border-radius:9px;
  background:#fff;color:var(--adm-ink);font:inherit;
}
.adm-area{resize:vertical;min-height:80px;line-height:1.55}
.adm-area.code{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:13px;min-height:150px}
.adm-input:focus,.adm-select:focus,.adm-area:focus{outline:2px solid rgba(18,80,58,.35);outline-offset:1px;border-color:var(--adm-accent)}
.adm-bar .adm-input,.adm-bar .adm-select{width:auto;min-width:190px}

.adm-btn{padding:9px 15px;border-radius:9px;font-size:14px;font-weight:500;border:1px solid transparent;white-space:nowrap}
.adm-btn--primary{background:var(--adm-accent);color:#fff}
.adm-btn--primary:hover{background:#0F3C2D}
.adm-btn--ghost{border-color:var(--adm-line);background:#fff}
.adm-btn--ghost:hover{border-color:var(--adm-accent);color:var(--adm-accent)}
.adm-btn--danger{color:var(--adm-danger);border-color:#EBD3D1;background:#fff}
.adm-btn--danger:hover{background:#FCF2F1}
.adm-btn[disabled]{opacity:.5;pointer-events:none}

.adm-file{display:flex;flex-direction:column;gap:8px}
.adm-file input[type=file]{font:inherit;font-size:13.5px;color:var(--adm-muted)}
.adm-file-cur{display:flex;align-items:center;gap:10px;flex-wrap:wrap;padding:8px 10px;
  border:1px solid var(--adm-line);border-radius:9px;background:#FAFBFA;font-size:13.5px}
.adm-file-cur a{color:var(--adm-accent);text-decoration:underline;word-break:break-all}
.adm-file-cur .size{color:var(--adm-muted);font-variant-numeric:tabular-nums}
.adm-file-cur .adm-btn{margin-inline-start:auto;padding:5px 10px;font-size:13px}

.adm-card{background:var(--adm-card);border:1px solid var(--adm-line);border-radius:14px}
.adm-split{display:grid;grid-template-columns:300px 1fr;gap:18px;align-items:start}
@media (max-width:1100px){.adm-split{grid-template-columns:1fr}}

.adm-list{max-height:calc(100vh - 210px);overflow:auto}
.adm-list .grp{position:sticky;top:0;background:#EEF2F0;padding:6px 14px;font-size:11px;
  letter-spacing:.12em;text-transform:uppercase;color:var(--adm-muted);z-index:1}
.adm-list button{display:block;width:100%;text-align:left;padding:10px 14px;border-bottom:1px solid var(--adm-line);font-size:14px}
.adm-list button:hover{background:#F7F9F8}
.adm-list button.on{background:#EAF2EE;box-shadow:inset 3px 0 0 var(--adm-accent);font-weight:600}
.adm-list .meta{display:block;font-size:12px;color:var(--adm-muted);font-weight:400;margin-top:2px}
.adm-list .off{opacity:.5}

.adm-form{padding:20px 22px;display:flex;flex-direction:column;gap:16px}
.adm-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:14px}
.adm-field label{display:block;font-size:12.5px;font-weight:600;color:var(--adm-muted);margin-bottom:5px}
.adm-field .hint{font-size:12px;color:var(--adm-muted);margin-top:5px}
.adm-field .err{font-size:12px;color:var(--adm-danger);margin-top:5px}
.adm-check{display:flex;align-items:center;gap:9px;font-size:14px;padding-top:22px}
.adm-check input{width:17px;height:17px;accent-color:var(--adm-accent)}

.adm-tabs{display:flex;gap:4px;margin-bottom:7px}
.adm-tabs button{padding:4px 10px;border-radius:99px;font-size:11.5px;font-weight:600;
  letter-spacing:.04em;color:var(--adm-muted);background:#EEF2F0}
.adm-tabs button.on{background:var(--adm-accent);color:#fff}
.adm-tabs button.empty::after{content:"";display:inline-block;width:5px;height:5px;border-radius:50%;
  background:var(--adm-gold);margin-inline-start:6px;vertical-align:middle}
.adm-tabs .rtl{direction:rtl}

.adm-foot{display:flex;gap:10px;align-items:center;padding:16px 22px;border-top:1px solid var(--adm-line);
  position:sticky;bottom:0;background:var(--adm-card);border-radius:0 0 14px 14px}
.adm-foot .spacer{flex:1}
.adm-msg{font-size:13px}
.adm-msg.ok{color:var(--adm-accent)}
.adm-msg.bad{color:var(--adm-danger)}

.adm-empty{padding:40px 22px;text-align:center;color:var(--adm-muted)}

.adm-login{min-height:100vh;display:grid;place-items:center;padding:20px}
.adm-login form{width:100%;max-width:380px;padding:28px;display:flex;flex-direction:column;gap:14px}
.adm-login h1{font-family:var(--f-display);font-size:26px;margin:0}
.adm-login p{color:var(--adm-muted);font-size:13.5px;margin:0}

.adm-table{width:100%;border-collapse:collapse;font-size:14px}
.adm-table th{text-align:left;font-size:11.5px;letter-spacing:.1em;text-transform:uppercase;
  color:var(--adm-muted);padding:10px 14px;border-bottom:1px solid var(--adm-line)}
.adm-table td{padding:11px 14px;border-bottom:1px solid var(--adm-line);vertical-align:top}
.adm-table tr.done{color:var(--adm-muted)}
</style>
