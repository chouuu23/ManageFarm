<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Tree Management — Arboris</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600;700&family=IBM+Plex+Sans:wght@300;400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
:root {
  --sidebar-bg:   #0F1F18;
  --sidebar-mid:  #162B1F;
  --sidebar-line: rgba(255,255,255,0.06);
  --accent:       #2D6A4F;
  --accent-hi:    #40916C;
  --accent-glow:  rgba(45,106,79,0.18);
  --leaf:         #52B788;
  --gold:         #B5945A;
  --gold-lt:      #D4AF7A;
  --rust:         #A0522D;
  --danger:       #C0392B;
  --canvas:       #F4F1EC;
  --surface:      #FFFFFF;
  --surface2:     #F9F7F3;
  --border:       #E2DDD5;
  --border-hi:    #C8C0B4;
  --ink:          #1A1510;
  --ink-mid:      #4A3F35;
  --ink-soft:     #8A7F75;
  --ink-faint:    #B8AFA6;
  --shadow-xs:    0 1px 3px rgba(26,21,16,0.06);
  --shadow-sm:    0 2px 8px rgba(26,21,16,0.08);
  --shadow-md:    0 6px 24px rgba(26,21,16,0.10);
  --shadow-lg:    0 16px 48px rgba(26,21,16,0.14);
  --r:            8px;
  --r-lg:         12px;
}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
body{font-family:'IBM Plex Sans',sans-serif;background:var(--canvas);color:var(--ink);min-height:100vh;overflow-x:hidden;font-size:14px;line-height:1.5}

/* ═══ SIDEBAR ═══ */
.sidebar{position:fixed;left:0;top:0;bottom:0;width:232px;background:var(--sidebar-bg);display:flex;flex-direction:column;z-index:100;border-right:1px solid rgba(255,255,255,0.04)}
.sidebar-brand{padding:24px 20px 20px;border-bottom:1px solid var(--sidebar-line);display:flex;align-items:center;gap:11px}
.brand-mark{width:34px;height:34px;border-radius:6px;flex-shrink:0;background:var(--accent);display:flex;align-items:center;justify-content:center}
.brand-mark svg{width:18px;height:18px;stroke:#fff;fill:none;stroke-width:1.8}
.brand-name{font-family:'Playfair Display',serif;font-size:17px;font-weight:600;color:#fff;letter-spacing:0.2px}
.brand-ver{font-size:10px;color:rgba(255,255,255,0.28);font-family:'IBM Plex Mono',monospace;letter-spacing:1.5px;text-transform:uppercase;margin-top:1px}
.sidebar-section-label{padding:20px 20px 6px;font-size:9.5px;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:rgba(255,255,255,0.22);font-family:'IBM Plex Mono',monospace}
.sidebar-nav{padding:4px 10px;flex:1;display:flex;flex-direction:column;gap:1px}
.nav-item{display:flex;align-items:center;gap:10px;padding:9px 12px;border-radius:6px;color:rgba(255,255,255,0.45);font-size:13px;font-weight:400;cursor:pointer;transition:all .18s;text-decoration:none}
.nav-item svg{width:16px;height:16px;flex-shrink:0;stroke:currentColor;fill:none;opacity:.7}
.nav-item:hover{background:rgba(255,255,255,0.05);color:rgba(255,255,255,0.75)}
.nav-item.active{background:var(--accent);color:#fff;font-weight:500}
.nav-item.active svg{opacity:1}
.sidebar-footer{padding:14px 10px;border-top:1px solid var(--sidebar-line)}
.user-row{display:flex;align-items:center;gap:10px;padding:9px 12px;border-radius:6px;cursor:pointer;transition:background .18s}
.user-row:hover{background:rgba(255,255,255,0.05)}
.user-avatar{width:30px;height:30px;border-radius:50%;background:var(--accent);display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:600;color:#fff;font-family:'IBM Plex Mono',monospace;flex-shrink:0}
.user-name{font-size:12.5px;color:rgba(255,255,255,0.7);font-weight:500}
.user-role{font-size:10.5px;color:rgba(255,255,255,0.28);font-family:'IBM Plex Mono',monospace}
.logout-icon{margin-left:auto;opacity:.3}
.logout-icon svg{width:14px;height:14px;stroke:#fff;fill:none}

/* ═══ MAIN ═══ */
.main{margin-left:232px;min-height:100vh;display:flex;flex-direction:column}

/* ═══ TOPBAR ═══ */
.topbar{position:sticky;top:0;z-index:50;background:rgba(244,241,236,0.93);backdrop-filter:blur(14px);border-bottom:1px solid var(--border);padding:0 32px;height:56px;display:flex;align-items:center;justify-content:space-between}
.breadcrumb{display:flex;align-items:center;gap:6px;font-size:12px;color:var(--ink-soft);font-family:'IBM Plex Mono',monospace}
.breadcrumb a{color:var(--ink-soft);text-decoration:none}
.breadcrumb a:hover{color:var(--accent)}
.breadcrumb-sep{color:var(--ink-faint)}
.breadcrumb-current{color:var(--accent);font-weight:500}
.topbar-right{display:flex;align-items:center;gap:8px}
.bell-wrap{position:relative}
.bell-btn{width:36px;height:36px;background:var(--surface);border:1px solid var(--border);border-radius:var(--r);display:flex;align-items:center;justify-content:center;cursor:pointer;transition:all .18s;position:relative}
.bell-btn svg{width:16px;height:16px;stroke:var(--ink-soft);fill:none}
.bell-btn:hover{border-color:var(--accent);background:var(--accent-glow)}
.bell-btn:hover svg{stroke:var(--accent)}
.notify-badge{position:absolute;top:-4px;right:-4px;background:var(--danger);color:#fff;font-size:9px;font-weight:700;min-width:16px;height:16px;padding:0 4px;border-radius:8px;display:none;border:2px solid var(--canvas);font-family:'IBM Plex Mono',monospace;align-items:center;justify-content:center}
.notify-panel{display:none;position:absolute;top:calc(100% + 8px);right:0;width:320px;background:var(--surface);border:1px solid var(--border);border-radius:var(--r-lg);box-shadow:var(--shadow-lg);z-index:999;overflow:hidden}
.notify-panel.open{display:block;animation:dropIn .18s ease}
.notify-panel-head{padding:12px 16px;border-bottom:1px solid var(--border);font-size:11px;font-weight:600;letter-spacing:1.2px;text-transform:uppercase;color:var(--ink-soft);background:var(--surface2);font-family:'IBM Plex Mono',monospace}
#notifyList{max-height:340px;overflow-y:auto}
#notifyList::-webkit-scrollbar{width:3px}
#notifyList::-webkit-scrollbar-thumb{background:var(--border);border-radius:2px}
.notify-item{padding:12px 16px;border-bottom:1px solid var(--border);transition:background .15s;cursor:pointer}
.notify-item:last-child{border-bottom:none}
.notify-item:hover{background:var(--surface2)}
.notify-item-title{font-size:13px;font-weight:500;color:var(--ink)}
.notify-item-sub{font-size:11.5px;color:var(--ink-soft);margin-top:2px;font-family:'IBM Plex Mono',monospace}
.notify-locate{display:inline-block;margin-top:5px;font-size:11px;font-weight:600;color:var(--accent)}
.notify-empty{padding:24px 16px;text-align:center;font-size:13px;color:var(--ink-faint)}
.divider-v{width:1px;height:22px;background:var(--border);margin:0 4px}
.btn-primary{font-family:'IBM Plex Sans',sans-serif;font-size:13px;font-weight:500;background:var(--accent);color:#fff;border:none;border-radius:var(--r);padding:0 18px;height:36px;cursor:pointer;display:inline-flex;align-items:center;gap:7px;transition:all .18s;box-shadow:0 1px 4px rgba(45,106,79,0.3)}
.btn-primary svg{width:14px;height:14px;stroke:currentColor;fill:none}
.btn-primary:hover{background:var(--accent-hi);box-shadow:0 3px 10px rgba(45,106,79,0.35)}

/* ═══ CONTENT ═══ */
.content{padding:28px 32px;flex:1}
.page-header{margin-bottom:28px}
.page-title{font-family:'Playfair Display',serif;font-size:26px;font-weight:600;color:var(--ink);letter-spacing:-0.3px;line-height:1.2}
.page-title em{color:var(--accent);font-style:italic}
.page-sub{font-size:13px;color:var(--ink-soft);margin-top:4px;font-weight:300}

/* ═══ STATS ═══ */
.stats-strip{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:24px}
.stat-card{background:var(--surface);border:1px solid var(--border);border-radius:var(--r-lg);padding:18px 20px;box-shadow:var(--shadow-xs);transition:box-shadow .2s,transform .2s;animation:riseIn .4s ease both}
.stat-card:nth-child(1){animation-delay:.04s}.stat-card:nth-child(2){animation-delay:.08s}.stat-card:nth-child(3){animation-delay:.12s}.stat-card:nth-child(4){animation-delay:.16s}
.stat-card:hover{box-shadow:var(--shadow-md);transform:translateY(-2px)}
.stat-top{display:flex;align-items:flex-start;justify-content:space-between;margin-bottom:12px}
.stat-icon-wrap{width:36px;height:36px;border-radius:8px;display:flex;align-items:center;justify-content:center}
.stat-icon-wrap svg{width:18px;height:18px;fill:none;stroke-width:1.6}
.stat-icon-wrap.green{background:rgba(45,106,79,0.10)}.stat-icon-wrap.green svg{stroke:var(--accent)}
.stat-icon-wrap.amber{background:rgba(181,148,90,0.12)}.stat-icon-wrap.amber svg{stroke:var(--gold)}
.stat-icon-wrap.teal{background:rgba(82,183,136,0.10)}.stat-icon-wrap.teal svg{stroke:var(--leaf)}
.stat-icon-wrap.rust{background:rgba(160,82,45,0.10)}.stat-icon-wrap.rust svg{stroke:var(--rust)}
.stat-trend{font-size:10.5px;font-family:'IBM Plex Mono',monospace;color:var(--ink-faint);font-weight:400;padding:2px 0}
.stat-value{font-family:'Playfair Display',serif;font-size:30px;font-weight:600;color:var(--ink);line-height:1}
.stat-label{font-size:11.5px;color:var(--ink-soft);font-weight:500;margin-top:4px;text-transform:uppercase;letter-spacing:.8px}

/* ═══ TOOLBAR ═══ */
.toolbar{display:flex;align-items:center;justify-content:space-between;margin-bottom:16px}
.toolbar-left{display:flex;align-items:center;gap:8px}
.section-title{font-family:'Playfair Display',serif;font-size:15px;font-weight:600;color:var(--ink)}
.count-badge{font-size:11px;font-weight:600;color:var(--ink-soft);background:var(--surface2);border:1px solid var(--border);padding:2px 9px;border-radius:20px;font-family:'IBM Plex Mono',monospace}

/* ═══ CATEGORY LIST ═══ */
.cat-list{display:flex;flex-direction:column;gap:10px}
.cat-section{animation:riseIn .35s ease both}

.cat-header{display:flex;align-items:center;background:var(--surface);border:1px solid var(--border);border-radius:var(--r-lg);cursor:pointer;transition:all .2s;box-shadow:var(--shadow-xs);overflow:hidden;user-select:none}
.cat-header:hover{border-color:var(--accent-hi);box-shadow:var(--shadow-sm)}
.cat-header.open{border-radius:var(--r-lg) var(--r-lg) 0 0;border-bottom-color:transparent;border-color:var(--accent)}
.cat-stripe{width:4px;align-self:stretch;flex-shrink:0;background:var(--accent);transition:background .2s}
.cat-header.open .cat-stripe{background:var(--accent-hi)}
.cat-ic{width:40px;height:40px;margin:14px 14px 14px 16px;flex-shrink:0;border-radius:8px;display:flex;align-items:center;justify-content:center;background:rgba(45,106,79,0.08);border:1px solid rgba(45,106,79,0.14)}
.cat-ic svg{width:20px;height:20px;stroke:var(--accent);fill:none;stroke-width:1.6}
.cat-info{flex:1;padding:14px 0}
.cat-name{font-family:'Playfair Display',serif;font-size:16px;font-weight:600;color:var(--ink);letter-spacing:-0.1px}
.cat-meta{font-size:11.5px;color:var(--ink-soft);margin-top:3px;display:flex;align-items:center;gap:10px;font-family:'IBM Plex Mono',monospace}
.cat-meta-sep{width:3px;height:3px;border-radius:50%;background:var(--ink-faint)}
.cat-right{display:flex;align-items:center;gap:10px;padding-right:16px;flex-shrink:0}
.tag{display:inline-flex;align-items:center;gap:5px;font-size:11.5px;font-weight:500;padding:4px 12px;border-radius:4px;font-family:'IBM Plex Mono',monospace;letter-spacing:.2px}
.tag svg{width:11px;height:11px;stroke:currentColor;fill:none}
.tag-green{background:rgba(45,106,79,0.08);color:var(--accent);border:1px solid rgba(45,106,79,0.16)}
.tag-amber{background:rgba(181,148,90,0.09);color:#8A6A30;border:1px solid rgba(181,148,90,0.2)}
.chevron-btn{width:28px;height:28px;display:flex;align-items:center;justify-content:center;border-radius:5px;transition:all .2s}
.chevron-btn svg{width:14px;height:14px;stroke:var(--ink-soft);fill:none;transition:transform .25s}
.cat-header.open .chevron-btn svg{transform:rotate(90deg)}

.cat-body{display:none;background:var(--surface2);border:1px solid var(--accent);border-top:none;border-radius:0 0 var(--r-lg) var(--r-lg);padding:12px}
.cat-body.open{display:block;animation:slideDown .2s ease}

/* ═══ ZONE CARDS ═══ */
.zone-list{display:flex;flex-direction:column;gap:8px}
.zone-card{background:var(--surface);border:1px solid var(--border);border-radius:var(--r);overflow:hidden;box-shadow:var(--shadow-xs)}
.zone-card-head{display:flex;align-items:center;gap:12px;padding:10px 16px;cursor:pointer;transition:background .16s;user-select:none}
.zone-card-head:hover{background:rgba(45,106,79,0.04)}
.zone-card-head.open{background:rgba(45,106,79,0.05);border-bottom:1px solid var(--border)}
.zone-letter-badge{width:28px;height:28px;border-radius:5px;flex-shrink:0;background:var(--accent);display:flex;align-items:center;justify-content:center;font-family:'IBM Plex Mono',monospace;font-size:12px;font-weight:700;color:#fff}
.zone-label-text{font-size:13px;font-weight:500;color:var(--ink);flex:1}
.zone-tree-count{font-size:11px;color:var(--ink-soft);font-family:'IBM Plex Mono',monospace;background:var(--surface2);border:1px solid var(--border);padding:2px 9px;border-radius:20px}
.zone-chevron{transition:transform .22s}
.zone-chevron svg{width:12px;height:12px;stroke:var(--ink-faint);fill:none}
.zone-card-head.open .zone-chevron{transform:rotate(90deg)}

.zone-tree-body{display:none}
.zone-tree-body.open{display:block;animation:slideDown .18s ease}

/* ═══ TREE TABLE ═══ */
.tree-table{width:100%;border-collapse:collapse}
.tree-table thead tr{background:var(--surface2);border-bottom:1px solid var(--border)}
.tree-table th{padding:8px 16px;text-align:left;font-size:10.5px;font-weight:600;letter-spacing:1.5px;text-transform:uppercase;color:var(--ink-soft);font-family:'IBM Plex Mono',monospace;white-space:nowrap}
.tree-table td{padding:11px 16px;border-bottom:1px solid var(--border);vertical-align:middle}
.tree-table tbody tr:last-child td{border-bottom:none}
.tree-table tbody tr{transition:background .14s}
.tree-table tbody tr:hover{background:rgba(45,106,79,0.03)}
.tree-id{font-family:'IBM Plex Mono',monospace;font-size:13.5px;color:var(--accent);font-weight:500}
.zone-tag{display:inline-flex;align-items:center;gap:5px;font-size:11.5px;font-weight:500;color:var(--ink-mid);background:var(--surface2);border:1px solid var(--border);padding:3px 10px;border-radius:4px;font-family:'IBM Plex Mono',monospace}
.date-mono{font-family:'IBM Plex Mono',monospace;font-size:12px;color:var(--ink-soft)}
.status-dot{display:inline-flex;align-items:center;gap:6px;font-size:12.5px;color:var(--ink-mid)}
.status-dot::before{content:'';display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--leaf)}
.btn-detail{font-family:'IBM Plex Sans',sans-serif;font-size:12px;font-weight:500;background:transparent;color:var(--accent);border:1px solid rgba(45,106,79,0.3);border-radius:5px;padding:5px 13px;cursor:pointer;transition:all .16s}
.btn-detail:hover{background:var(--accent);color:#fff;border-color:var(--accent)}
.btn-detail.active{background:var(--accent);color:#fff;border-color:var(--accent)}

@keyframes rowFlash{0%{background:rgba(181,148,90,0.2)}70%{background:rgba(181,148,90,0.08)}100%{background:transparent}}
.row-flash td{animation:rowFlash 2.5s ease forwards}

/* ═══ DETAIL PANEL ═══ */
.detail-row td{padding:0!important;border-bottom:none!important}
.detail-panel{padding:18px 20px;background:#F0EDE6;border-top:1px solid var(--border)}
.detail-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px}
.branch-card{background:var(--surface);border:1px solid var(--border);border-radius:var(--r);padding:14px;box-shadow:var(--shadow-xs)}
.branch-head{font-size:12px;font-weight:600;color:var(--accent-hi);text-transform:uppercase;letter-spacing:1px;margin-bottom:10px;padding-bottom:8px;border-bottom:1px solid var(--border);font-family:'IBM Plex Mono',monospace;display:flex;align-items:center;gap:7px}
.branch-head svg{width:13px;height:13px;stroke:currentColor;fill:none}
.child-row{background:var(--surface2);border-left:2.5px solid var(--accent-hi);padding:9px 12px;margin-bottom:6px;border-radius:0 5px 5px 0}
.child-row:last-child{margin-bottom:0}
.child-label{font-size:12px;font-weight:600;color:var(--ink-mid)}
.child-date{font-size:10.5px;color:var(--ink-faint);font-family:'IBM Plex Mono',monospace;margin:2px 0 7px}
.fruit-tags{display:flex;flex-wrap:wrap;gap:4px}
.ftag{font-size:10.5px;font-weight:500;padding:2px 8px;border-radius:3px;font-family:'IBM Plex Mono',monospace;display:flex;align-items:center;gap:4px}
.ftag::before{content:'';width:5px;height:5px;border-radius:50%;flex-shrink:0}
.ftag.growing{background:rgba(181,148,90,0.1);color:#7A5E28;border:1px solid rgba(181,148,90,0.2)}.ftag.growing::before{background:var(--gold)}
.ftag.ready{background:rgba(45,106,79,0.09);color:var(--accent);border:1px solid rgba(45,106,79,0.18)}.ftag.ready::before{background:var(--leaf)}
.ftag.harvested{background:rgba(160,82,45,0.08);color:var(--rust);border:1px solid rgba(160,82,45,0.16)}.ftag.harvested::before{background:var(--rust)}
.no-data{font-size:12.5px;color:var(--ink-faint);font-style:italic;text-align:center;padding:16px}

/* ═══ MODAL ═══ */
.modal-overlay{display:none;position:fixed;inset:0;background:rgba(15,31,24,0.55);backdrop-filter:blur(6px);z-index:1000;align-items:flex-start;justify-content:center;padding:36px 20px;overflow-y:auto}
.modal-overlay.open{display:flex;animation:backdropIn .22s ease}
.modal{background:var(--surface);width:100%;max-width:520px;border-radius:14px;padding:32px;box-shadow:var(--shadow-lg);position:relative;margin-bottom:40px;animation:modalIn .28s cubic-bezier(.22,1,.36,1);border:1px solid var(--border)}
.modal-close{position:absolute;top:16px;right:16px;width:28px;height:28px;background:var(--surface2);border:1px solid var(--border);border-radius:5px;cursor:pointer;display:flex;align-items:center;justify-content:center;color:var(--ink-soft);transition:all .16s}
.modal-close svg{width:13px;height:13px;stroke:currentColor;fill:none}
.modal-close:hover{background:rgba(192,57,43,0.08);color:var(--danger);border-color:rgba(192,57,43,0.2)}
.modal-kicker{font-size:10.5px;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:var(--accent);font-family:'IBM Plex Mono',monospace;margin-bottom:6px}
.modal-title{font-family:'Playfair Display',serif;font-size:22px;font-weight:600;color:var(--ink);margin-bottom:4px}
.modal-sub{font-size:13px;color:var(--ink-soft);margin-bottom:24px;font-weight:300}
.modal-divider{height:1px;background:var(--border);margin:20px 0 16px;position:relative}
.modal-divider span{position:absolute;top:50%;left:0;transform:translateY(-50%);background:var(--surface);padding-right:12px;font-size:10.5px;font-weight:600;letter-spacing:1.5px;text-transform:uppercase;color:var(--ink-soft);font-family:'IBM Plex Mono',monospace}
.form-row{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.form-group{margin-bottom:12px}
.form-label{display:block;font-size:11px;font-weight:600;letter-spacing:1px;text-transform:uppercase;color:var(--ink-soft);margin-bottom:6px;font-family:'IBM Plex Mono',monospace}
.form-input,.form-select{width:100%;font-family:'IBM Plex Sans',sans-serif;font-size:13.5px;color:var(--ink);background:var(--surface2);border:1px solid var(--border);border-radius:6px;padding:9px 12px;outline:none;transition:border-color .16s,box-shadow .16s}
.form-input:focus,.form-select:focus{border-color:var(--accent);background:var(--surface);box-shadow:0 0 0 3px rgba(45,106,79,0.1)}
.form-input::placeholder{color:var(--ink-faint)}
.form-select{appearance:none;-webkit-appearance:none;cursor:pointer;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='10' height='6'%3E%3Cpath d='M1 1l4 4 4-4' stroke='%238A7F75' stroke-width='1.5' fill='none' stroke-linecap='round'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:right 12px center;padding-right:32px}
.m-branch{background:var(--surface2);border:1px solid var(--border);border-radius:8px;padding:14px;margin-bottom:10px}
.m-branch-head{font-size:11.5px;font-weight:600;color:var(--accent);margin-bottom:12px;text-transform:uppercase;letter-spacing:.8px;font-family:'IBM Plex Mono',monospace}
.m-child{background:var(--surface);border:1px solid var(--border);border-left:2.5px solid var(--accent-hi);border-radius:0 6px 6px 0;padding:12px 14px;margin-top:8px}
.m-child-head{font-size:11px;font-weight:600;color:var(--ink-mid);margin-bottom:10px;text-transform:uppercase;letter-spacing:.8px;font-family:'IBM Plex Mono',monospace}
.m-fruit{background:var(--surface2);border-radius:6px;padding:12px;margin-top:8px;border:1px dashed var(--border-hi)}
.m-fruit-head{font-size:11px;font-weight:600;color:var(--ink-soft);margin-bottom:10px;text-transform:uppercase;letter-spacing:.8px;font-family:'IBM Plex Mono',monospace}
.fruit-grid{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px}
.ripening-result{font-size:11.5px;color:var(--accent);background:rgba(45,106,79,0.06);padding:6px 10px;border-radius:5px;margin-top:8px;font-family:'IBM Plex Mono',monospace;font-weight:500;border:1px solid rgba(45,106,79,0.12)}
.btn-sm{font-family:'IBM Plex Sans',sans-serif;font-size:12px;font-weight:500;background:transparent;color:var(--accent);border:1px solid rgba(45,106,79,0.3);border-radius:5px;padding:6px 12px;cursor:pointer;transition:all .15s;display:inline-flex;align-items:center;gap:5px;margin-top:8px}
.btn-sm svg{width:12px;height:12px;stroke:currentColor;fill:none}
.btn-sm:hover{background:var(--accent);color:#fff}
.modal-actions{display:flex;gap:8px;margin-top:20px}
.btn-save{flex:1;font-family:'IBM Plex Sans',sans-serif;font-size:13.5px;font-weight:600;background:var(--accent);color:#fff;border:none;border-radius:7px;padding:11px;cursor:pointer;transition:all .18s;box-shadow:0 2px 8px rgba(45,106,79,0.25)}
.btn-save:hover{background:var(--accent-hi)}
.btn-cancel{font-family:'IBM Plex Sans',sans-serif;font-size:13.5px;font-weight:500;background:var(--surface2);color:var(--ink-mid);border:1px solid var(--border);border-radius:7px;padding:11px 20px;cursor:pointer;transition:all .18s}
.btn-cancel:hover{border-color:var(--danger);color:var(--danger);background:rgba(192,57,43,0.04)}

/* ═══ TOAST ═══ */
.toast{position:fixed;bottom:24px;right:24px;background:var(--ink);color:#fff;padding:12px 20px;border-radius:8px;font-size:13px;font-weight:500;box-shadow:var(--shadow-lg);z-index:2000;display:flex;align-items:center;gap:9px;animation:toastIn .3s cubic-bezier(.22,1,.36,1);max-width:340px}
.toast-icon{width:20px;height:20px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.toast-icon.ok{background:var(--leaf)}.toast-icon.err{background:var(--danger)}
.toast-icon svg{width:11px;height:11px;stroke:#fff;fill:none;stroke-width:2.5}

/* ═══ EMPTY ═══ */
.empty-state{text-align:center;padding:56px 20px;color:var(--ink-faint)}
.empty-state svg{width:40px;height:40px;stroke:var(--border-hi);fill:none;margin:0 auto 12px;display:block}
.empty-state p{font-size:13.5px}

/* ═══ ANIMATIONS ═══ */
@keyframes riseIn{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:translateY(0)}}
@keyframes slideDown{from{opacity:0;transform:translateY(-6px)}to{opacity:1;transform:translateY(0)}}
@keyframes dropIn{from{opacity:0;transform:translateY(-8px)}to{opacity:1;transform:translateY(0)}}
@keyframes backdropIn{from{opacity:0}to{opacity:1}}
@keyframes modalIn{from{opacity:0;transform:translateY(20px) scale(0.98)}to{opacity:1;transform:translateY(0) scale(1)}}
@keyframes toastIn{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:translateY(0)}}

::-webkit-scrollbar{width:5px;height:5px}
::-webkit-scrollbar-track{background:transparent}
::-webkit-scrollbar-thumb{background:var(--border);border-radius:3px}
::-webkit-scrollbar-thumb:hover{background:var(--border-hi)}

@media(max-width:900px){
  .sidebar{width:60px}
  .brand-name,.brand-ver,.nav-item span,.user-name,.user-role,.logout-icon{display:none}
  .nav-item{justify-content:center;padding:10px}
  .main{margin-left:60px}
  .stats-strip{grid-template-columns:repeat(2,1fr)}
}
</style>
</head>
<body>

<!-- SIDEBAR -->
<aside class="sidebar">
  <div class="sidebar-brand">
    <div class="brand-mark">
      <svg viewBox="0 0 24 24"><path d="M12 2L7 10h3l-3 7h4v5h2v-5h4l-3-7h3L12 2z"/></svg>
    </div>
    <div>
      <div class="brand-name">Arboris</div>
      <div class="brand-ver">Enterprise</div>
    </div>
  </div>
  <div class="sidebar-section-label">Navigation</div>
  <nav class="sidebar-nav">
    <a href="admin.html" class="nav-item">
      <svg viewBox="0 0 24 24"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg>
      <span>Dashboard</span>
    </a>
    <a href="tree.html" class="nav-item active">
      <svg viewBox="0 0 24 24"><path d="M12 2L7 10h3l-3 7h4v5h2v-5h4l-3-7h3L12 2z"/></svg>
      <span>Tree Management</span>
    </a>
    <a href="user.html" class="nav-item">
      <svg viewBox="0 0 24 24"><circle cx="12" cy="7" r="4"/><path d="M4 20c0-4 3.6-7 8-7s8 3 8 7"/></svg>
      <span>Users</span>
    </a>
  </nav>
  <div class="sidebar-footer">
    <div class="user-row" onclick="handleLogout()">
      <div class="user-avatar" id="avatarInitial">A</div>
      <div>
        <div class="user-name" id="userName">Admin</div>
        <div class="user-role" id="userRole">SUPER ADMIN</div>
      </div>
      <div class="logout-icon"><svg viewBox="0 0 24 24"><path d="M17 16l4-4-4-4M21 12H9M13 4H5v16h8"/></svg></div>
    </div>
  </div>
</aside>

<!-- MAIN -->
<div class="main">

  <!-- TOPBAR -->
  <div class="topbar">
    <div class="breadcrumb">
      <a href="admin.html">Arboris</a>
      <span class="breadcrumb-sep">/</span>
      <span class="breadcrumb-current">Tree Management</span>
    </div>
    <div class="topbar-right">
      <div class="bell-wrap">
        <div class="bell-btn" onclick="toggleNotify()" id="bellBtn">
          <svg viewBox="0 0 24 24"><path d="M18 8A6 6 0 006 8c0 7-3 9-3 9h18s-3-2-3-9M13.73 21a2 2 0 01-3.46 0"/></svg>
          <span class="notify-badge" id="notifyCount"></span>
        </div>
        <div class="notify-panel" id="notifyPanel">
          <div class="notify-panel-head">Harvest Queue</div>
          <div id="notifyList"><div class="notify-empty">No items pending</div></div>
        </div>
      </div>
      <div class="divider-v"></div>
      <button class="btn-primary" onclick="openModal()">
        <svg viewBox="0 0 24 24"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
        Add Tree
      </button>
    </div>
  </div>

  <!-- CONTENT -->
  <div class="content">
    <div class="page-header">
      <h1 class="page-title">Tree <em>Management</em></h1>
      <p class="page-sub">Category-based overview — expand to inspect zones and individual trees</p>
    </div>

    <!-- STATS -->
    <div class="stats-strip">
      <div class="stat-card">
        <div class="stat-top">
          <div class="stat-icon-wrap green"><svg viewBox="0 0 24 24"><path d="M12 2L7 10h3l-3 7h4v5h2v-5h4l-3-7h3L12 2z"/></svg></div>
          <span class="stat-trend">Total</span>
        </div>
        <div class="stat-value" id="statTrees">—</div>
        <div class="stat-label">Trees</div>
      </div>
      <div class="stat-card">
        <div class="stat-top">
          <div class="stat-icon-wrap amber"><svg viewBox="0 0 24 24"><path d="M12 22V8M12 8C12 8 8 6 5 9M12 8c0 0 4-2 7 1M7 14c-2 1-4 3-2 5M17 14c2 1 4 3 2 5"/></svg></div>
          <span class="stat-trend">Total</span>
        </div>
        <div class="stat-value" id="statBranches">—</div>
        <div class="stat-label">Branches</div>
      </div>
      <div class="stat-card">
        <div class="stat-top">
          <div class="stat-icon-wrap teal"><svg viewBox="0 0 24 24"><circle cx="12" cy="13" r="6"/><path d="M12 7V5M12 5C12 5 15 3 17 4M12 5C12 5 9 3 7 4"/></svg></div>
          <span class="stat-trend">Total</span>
        </div>
        <div class="stat-value" id="statFruits">—</div>
        <div class="stat-label">Fruits</div>
      </div>
      <div class="stat-card">
        <div class="stat-top">
          <div class="stat-icon-wrap rust"><svg viewBox="0 0 24 24"><polyline points="20 6 9 17 4 12"/></svg></div>
          <span class="stat-trend">Pending</span>
        </div>
        <div class="stat-value" id="statReady">—</div>
        <div class="stat-label">Ready to Harvest</div>
      </div>
    </div>

    <!-- TOOLBAR -->
    <div class="toolbar">
      <div class="toolbar-left">
        <span class="section-title">Category Overview</span>
        <span class="count-badge" id="catCount">—</span>
      </div>
    </div>

    <!-- TREE PANEL -->
    <div class="cat-list" id="treePanel">
      <div class="empty-state">
        <svg viewBox="0 0 24 24"><path d="M12 2L7 10h3l-3 7h4v5h2v-5h4l-3-7h3L12 2z"/></svg>
        <p>Loading plantation data…</p>
      </div>
    </div>

  </div>
</div>

<!-- MODAL -->
<div class="modal-overlay" id="modalOverlay" onclick="overlayClick(event)">
  <div class="modal">
    <button class="modal-close" onclick="closeModal()">
      <svg viewBox="0 0 24 24"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
    </button>
    <div class="modal-kicker">New Record</div>
    <div class="modal-title">Register Tree</div>
    <div class="modal-sub">Assign zone, category, and structural details</div>
    <div class="form-row">
      <div class="form-group"><label class="form-label">Zone</label><select class="form-select" id="zoneSelect"></select></div>
      <div class="form-group"><label class="form-label">Tree No.</label><input class="form-input" id="treeNumber" type="number" placeholder="e.g. 1"></div>
    </div>
    <div class="form-row">
      <div class="form-group"><label class="form-label">Category</label><select class="form-select" id="categorySelect"></select></div>
      <div class="form-group"><label class="form-label">Planted Date</label><input class="form-input" id="plantedDate" type="date"></div>
    </div>
    <div class="modal-divider"><span>Branch Structure</span></div>
    <div id="branchContainer"></div>
    <button class="btn-sm" onclick="addBranch()">
      <svg viewBox="0 0 24 24"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
      Add Branch
    </button>
    <div class="modal-actions">
      <button class="btn-save" onclick="saveAll()">Save Record</button>
      <button class="btn-cancel" onclick="closeModal()">Cancel</button>
    </div>
  </div>
</div>

<script>
let lastCount=0,branchIndex=0;
const token=localStorage.getItem("access");
const API="http://127.0.0.1:8000/api";
const fruitTreeMap=new Map(),fruitInfoMap=new Map();

function authFetch(url){return fetch(url,{headers:{"Authorization":"Bearer "+token}}).then(r=>r.json())}

function handleLogout(){
  if(confirm("Sign out of Arboris?")){localStorage.removeItem("access");window.location.href="login.html"}
}

function showToast(msg,type="ok"){
  const icon=type==="ok"
    ?`<svg viewBox="0 0 24 24"><polyline points="20 6 9 17 4 12"/></svg>`
    :`<svg viewBox="0 0 24 24"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>`;
  const t=document.createElement("div");
  t.className="toast";
  t.innerHTML=`<div class="toast-icon ${type}">${icon}</div><span>${msg}</span>`;
  document.body.appendChild(t);
  setTimeout(()=>t.remove(),3500);
}

async function loadNotifications(){
  try{
    const[fruits,children,branches,trees,zones]=await Promise.all([
      authFetch(`${API}/fruits/`),authFetch(`${API}/child-branches/`),
      authFetch(`${API}/branches/`),authFetch(`${API}/trees/`),authFetch(`${API}/zones/`)
    ]);
    fruits.forEach(f=>{
      const child=children.find(c=>c.id===f.child_branch);
      const branch=child?branches.find(b=>b.id===child.branch):null;
      if(branch){
        const tree=trees.find(t=>t.id===branch.tree);
        const zoneId=tree?(tree.zone?.id??tree.zone):null;
        const zone=zoneId?zones.find(z=>z.id===zoneId):null;
        fruitTreeMap.set(f.id,branch.tree);
        fruitInfoMap.set(f.id,{treeId:branch.tree,treeNumber:tree?tree.tree_number:"?",zoneName:zone?zone.name:"?"});
      }
    });
    const ready=fruits.filter(f=>f.harvest_status.toLowerCase().includes("ready"));
    const badge=document.getElementById("notifyCount");
    const list=document.getElementById("notifyList");
    document.getElementById("statFruits").textContent=fruits.length;
    document.getElementById("statReady").textContent=ready.length;
    if(ready.length>0){
      badge.style.display="flex";badge.innerText=ready.length;
      if(ready.length>lastCount)showToast(`${ready.length} fruit(s) ready for harvest`,"ok");
      lastCount=ready.length;
      list.innerHTML=ready.map(f=>{
        const info=fruitInfoMap.get(f.id)??{};
        return`<div class="notify-item" onclick="goToTree(${f.id})">
          <div class="notify-item-title">Fruit #${f.fruit_number}</div>
          <div class="notify-item-sub">Tree ${info.treeNumber??"?"} &nbsp;·&nbsp; Zone ${info.zoneName??"?"}</div>
          <span class="notify-locate">Locate tree &rarr;</span>
        </div>`;
      }).join("");
    }else{
      badge.style.display="none";
      list.innerHTML=`<div class="notify-empty">No items pending harvest</div>`;
    }
  }catch(e){}
}

function goToTree(fruitId){
  const treeId=fruitTreeMap.get(fruitId);
  if(!treeId){showToast("Could not locate tree","err");return}
  document.getElementById("notifyPanel").classList.remove("open");
  document.querySelectorAll(".cat-body").forEach(b=>{b.classList.add("open");const h=b.previousElementSibling;if(h)h.classList.add("open")});
  document.querySelectorAll(".zone-tree-body").forEach(b=>{b.classList.add("open");const h=b.previousElementSibling;if(h)h.classList.add("open")});
  setTimeout(()=>{
    const row=document.getElementById(`tree_row_${treeId}`);
    if(!row){showToast("Tree row not found","err");return}
    row.scrollIntoView({behavior:"smooth",block:"center"});
    row.classList.remove("row-flash");void row.offsetWidth;
    row.classList.add("row-flash");
    setTimeout(()=>row.classList.remove("row-flash"),2600);
  },200);
}

function toggleNotify(){document.getElementById("notifyPanel").classList.toggle("open")}
document.addEventListener("click",e=>{
  if(!e.target.closest("#bellBtn")&&!e.target.closest("#notifyPanel"))
    document.getElementById("notifyPanel").classList.remove("open");
});

async function loadTrees(){
  try{
    const[categories,zones,trees,branches]=await Promise.all([
      authFetch(`${API}/tree-categories/`),authFetch(`${API}/zones/`),
      authFetch(`${API}/trees/`),authFetch(`${API}/branches/`)
    ]);
    document.getElementById("statTrees").textContent=trees.length;
    document.getElementById("statBranches").textContent=branches.length;
    const panel=document.getElementById("treePanel");
    panel.innerHTML="";
    if(!trees.length){
      panel.innerHTML=`<div class="empty-state"><svg viewBox="0 0 24 24"><path d="M12 2L7 10h3l-3 7h4v5h2v-5h4l-3-7h3L12 2z"/></svg><p>No trees registered. Click <strong>Add Tree</strong> to begin.</p></div>`;
      return;
    }
    const byCategory=new Map();
    trees.forEach(t=>{const cid=t.category;if(!byCategory.has(cid))byCategory.set(cid,[]);byCategory.get(cid).push(t)});
    document.getElementById("catCount").textContent=byCategory.size+" "+(byCategory.size===1?"category":"categories");
    let catIdx=0;
    byCategory.forEach((catTrees,catId)=>{
      const cat=categories.find(c=>c.id===catId)||{name:"Uncategorised"};
      const uniqueZones=[...new Set(catTrees.map(t=>t.zone?.id??t.zone))];
      const section=document.createElement("div");
      section.className="cat-section";
      section.style.animationDelay=(catIdx*0.07+0.05)+"s";
      const catBodyId=`catBody_${catId}`;
      const hdr=document.createElement("div");
      hdr.className="cat-header";
      hdr.innerHTML=`
        <div class="cat-stripe"></div>
        <div class="cat-ic"><svg viewBox="0 0 24 24"><path d="M12 2L7 10h3l-3 7h4v5h2v-5h4l-3-7h3L12 2z"/></svg></div>
        <div class="cat-info">
          <div class="cat-name">${cat.name}</div>
          <div class="cat-meta">
            <span>${catTrees.length} Tree${catTrees.length!==1?"s":""}</span>
            <span class="cat-meta-sep"></span>
            <span>${uniqueZones.length} Zone${uniqueZones.length!==1?"s":""}</span>
          </div>
        </div>
        <div class="cat-right">
          <span class="tag tag-green"><svg viewBox="0 0 24 24"><path d="M12 2L7 10h3l-3 7h4v5h2v-5h4l-3-7h3L12 2z"/></svg>${catTrees.length} Trees</span>
          <span class="tag tag-amber"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41"/></svg>${uniqueZones.length} Zone${uniqueZones.length!==1?"s":""}</span>
          <div class="chevron-btn"><svg viewBox="0 0 24 24"><polyline points="9 18 15 12 9 6"/></svg></div>
        </div>`;
      hdr.onclick=()=>toggleCat(hdr,catBodyId);
      const body=document.createElement("div");
      body.className="cat-body";body.id=catBodyId;
      const zoneList=document.createElement("div");
      zoneList.className="zone-list";
      const byZone=new Map();
      catTrees.forEach(t=>{const zid=t.zone?.id??t.zone;if(!byZone.has(zid))byZone.set(zid,[]);byZone.get(zid).push(t)});
      let zIdx=0;
      byZone.forEach((zoneTrees,zoneId)=>{
        const zone=zones.find(z=>z.id===zoneId)||{name:String(zoneId)};
        const zBodyId=`zBody_${catId}_${zoneId}`;
        const zCard=document.createElement("div");
        zCard.className="zone-card";
        const zHead=document.createElement("div");
        zHead.className="zone-card-head"+(zIdx===0?" open":"");
        zHead.innerHTML=`
          <div class="zone-letter-badge">${String(zone.name).charAt(0).toUpperCase()}</div>
          <span class="zone-label-text">Zone ${zone.name}</span>
          <span class="zone-tree-count">${zoneTrees.length} Tree${zoneTrees.length!==1?"s":""}</span>
          <span class="zone-chevron"><svg viewBox="0 0 24 24"><polyline points="9 18 15 12 9 6"/></svg></span>`;
        zHead.onclick=()=>toggleZone(zHead,zBodyId);
        const zBody=document.createElement("div");
        zBody.className="zone-tree-body"+(zIdx===0?" open":"");
        zBody.id=zBodyId;
        zBody.innerHTML=`
          <table class="tree-table">
            <thead><tr>
              <th>Tree ID</th><th>Zone</th><th>Planted Date</th><th>Status</th><th>Detail</th>
            </tr></thead>
            <tbody>${zoneTrees.map(t=>`
              <tr id="tree_row_${t.id}">
                <td><span class="tree-id">T-${String(t.tree_number).padStart(3,"0")}</span></td>
                <td><span class="zone-tag">Zone ${zone.name}</span></td>
                <td><span class="date-mono">${t.planted_date?new Date(t.planted_date).toLocaleDateString("en-GB",{day:"2-digit",month:"short",year:"numeric"}):"—"}</span></td>
                <td><span class="status-dot">Active</span></td>
                <td><button class="btn-detail" onclick="toggleDetail(${t.id},this)">View</button></td>
              </tr>`).join("")}
            </tbody>
          </table>`;
        zCard.appendChild(zHead);
        zCard.appendChild(zBody);
        zoneList.appendChild(zCard);
        zIdx++;
      });
      body.appendChild(zoneList);
      section.appendChild(hdr);
      section.appendChild(body);
      panel.appendChild(section);
      catIdx++;
    });
  }catch(e){
    document.getElementById("treePanel").innerHTML=`<div class="empty-state"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg><p>Failed to load data. Please refresh.</p></div>`;
  }
}

function toggleCat(hdr,id){const b=document.getElementById(id);const o=b.classList.contains("open");b.classList.toggle("open",!o);hdr.classList.toggle("open",!o)}
function toggleZone(hdr,id){const b=document.getElementById(id);const o=b.classList.contains("open");b.classList.toggle("open",!o);hdr.classList.toggle("open",!o)}

async function toggleDetail(treeId,btn){
  const row=btn.closest("tr");
  const ex=document.getElementById("detail_"+treeId);
  if(ex){ex.remove();btn.textContent="View";btn.classList.remove("active");return}
  btn.textContent="Loading";btn.disabled=true;
  try{
    const[branches,children,fruits]=await Promise.all([
      authFetch(`${API}/branches/`),authFetch(`${API}/child-branches/`),authFetch(`${API}/fruits/`)
    ]);
    btn.textContent="Close";btn.disabled=false;btn.classList.add("active");
    const treeBranches=branches.filter(b=>b.tree==treeId);
    const colCount=row.cells.length;
    let html="";
    if(!treeBranches.length){
      html=`<p class="no-data">No branch data recorded for this tree.</p>`;
    }else{
      html=`<div class="detail-grid">`;
      treeBranches.forEach(branch=>{
        const childList=children.filter(c=>c.branch==branch.id);
        let bh=`<div class="branch-card"><div class="branch-head"><svg viewBox="0 0 24 24"><path d="M12 22V8M12 8C12 8 8 6 5 9M12 8c0 0 4-2 7 1M7 14c-2 1-4 3-2 5M17 14c2 1 4 3 2 5"/></svg>Branch ${branch.branch_number}</div>`;
        if(!childList.length)bh+=`<p class="no-data">No child branches</p>`;
        childList.forEach(child=>{
          const cf=fruits.filter(f=>f.child_branch==child.id);
          bh+=`<div class="child-row"><div class="child-label">Child Branch ${child.child_number}</div><div class="child-date">Grafted: ${child.grafting_date||"—"}</div><div class="fruit-tags">`;
          if(!cf.length)bh+=`<span style="font-size:11.5px;color:var(--ink-faint);font-style:italic;">No fruits</span>`;
          cf.forEach(f=>{
            const s=f.harvest_status.toLowerCase();
            const cls=s.includes("ready")?"ready":s.includes("harvest")?"harvested":"growing";
            bh+=`<span class="ftag ${cls}">#${f.fruit_number} · ${f.harvest_status}</span>`;
          });
          bh+=`</div></div>`;
        });
        bh+=`</div>`;html+=bh;
      });
      html+=`</div>`;
    }
    const dr=document.createElement("tr");
    dr.id="detail_"+treeId;dr.className="detail-row";
    dr.innerHTML=`<td colspan="${colCount}"><div class="detail-panel">${html}</div></td>`;
    row.insertAdjacentElement("afterend",dr);
  }catch(e){btn.textContent="View";btn.disabled=false;btn.classList.remove("active")}
}

function openModal(){
  branchIndex=0;
  document.getElementById("branchContainer").innerHTML="";
  document.getElementById("modalOverlay").classList.add("open");
  addBranch();
  authFetch(`${API}/zones/`).then(data=>{
    const seen=new Set(),unique=[];
    data.forEach(z=>{if(!seen.has(z.name)){seen.add(z.name);unique.push(z)}});
    unique.sort((a,b)=>a.name.localeCompare(b.name));
    document.getElementById("zoneSelect").innerHTML=unique.map(i=>`<option value="${i.id}">Zone ${i.name}</option>`).join("");
  });
  authFetch(`${API}/tree-categories/`).then(data=>{
    document.getElementById("categorySelect").innerHTML=data.map(i=>`<option value="${i.id}">${i.name}</option>`).join("");
  });
}
function closeModal(){document.getElementById("modalOverlay").classList.remove("open")}
function overlayClick(e){if(e.target===document.getElementById("modalOverlay"))closeModal()}

function addBranch(){
  branchIndex++;
  const div=document.createElement("div");
  div.className="m-branch";div.setAttribute("data-branch",branchIndex);
  div.innerHTML=`<div class="m-branch-head">Branch ${branchIndex}</div><div id="child_${branchIndex}"></div>
    <button class="btn-sm" onclick="addChild(${branchIndex})"><svg viewBox="0 0 24 24"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>Add Child Branch</button>`;
  document.getElementById("branchContainer").appendChild(div);
}
function addChild(id){
  const uid=Date.now();
  const div=document.createElement("div");
  div.className="m-child";
  div.innerHTML=`<div class="m-child-head">Child Branch</div>
    <div class="form-group" style="max-width:200px;"><label class="form-label">Grafting Date</label><input type="date" class="form-input grafting-date"></div>
    <div id="fruit_${uid}"></div>
    <button class="btn-sm" onclick="addFruit(${uid})" style="margin-top:6px;"><svg viewBox="0 0 24 24"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>Add Fruit</button>`;
  document.getElementById(`child_${id}`).appendChild(div);
}
function addFruit(id){
  const div=document.createElement("div");
  div.className="m-fruit";
  div.innerHTML=`<div class="m-fruit-head">Fruit Record</div>
    <div class="fruit-grid">
      <div class="form-group"><label class="form-label">Fruit No.</label><input class="form-input fruit-no" placeholder="e.g. 1"></div>
      <div class="form-group"><label class="form-label">Start Date</label><input type="date" class="form-input start-date" onchange="calcDate(this)"></div>
      <div class="form-group"><label class="form-label">Ripening Days</label><input class="form-input ripening-days" placeholder="e.g. 120" oninput="calcDate(this)"></div>
    </div>
    <div class="ripening-result">Ripening date: —</div>`;
  document.getElementById(`fruit_${id}`).appendChild(div);
}
function calcDate(el){
  const box=el.closest(".m-fruit");
  const start=box.querySelector(".start-date").value;
  const days=box.querySelector(".ripening-days").value;
  const res=box.querySelector(".ripening-result");
  if(!start||!days){res.textContent="Ripening date: —";return}
  const d=new Date(start);d.setDate(d.getDate()+parseInt(days));
  res.textContent="Ripening date: "+d.toLocaleDateString("en-GB",{day:"2-digit",month:"short",year:"numeric"});
}

async function saveAll(){
  try{
    const treeRes=await fetch(`${API}/trees/`,{method:"POST",headers:{"Content-Type":"application/json","Authorization":"Bearer "+token},body:JSON.stringify({tree_number:document.getElementById("treeNumber").value,zone:document.getElementById("zoneSelect").value,category:document.getElementById("categorySelect").value,planted_date:document.getElementById("plantedDate").value})});
    const tree=await treeRes.json();
    const bls=document.querySelectorAll(".m-branch");
    for(let i=0;i<bls.length;i++){
      const bRes=await fetch(`${API}/branches/`,{method:"POST",headers:{"Content-Type":"application/json","Authorization":"Bearer "+token},body:JSON.stringify({tree:tree.id,branch_number:i+1})});
      const branch=await bRes.json();
      const childs=bls[i].querySelectorAll(".m-child");
      for(let j=0;j<childs.length;j++){
        const cRes=await fetch(`${API}/child-branches/`,{method:"POST",headers:{"Content-Type":"application/json","Authorization":"Bearer "+token},body:JSON.stringify({branch:branch.id,child_number:j+1,grafting_date:childs[j].querySelector(".grafting-date").value})});
        const child=await cRes.json();
        const fEls=childs[j].querySelectorAll(".m-fruit");
        for(let k=0;k<fEls.length;k++){
          const start=fEls[k].querySelector(".start-date").value;
          const days=fEls[k].querySelector(".ripening-days").value;
          const rd=new Date(start);rd.setDate(rd.getDate()+parseInt(days));
          await fetch(`${API}/fruits/`,{method:"POST",headers:{"Content-Type":"application/json","Authorization":"Bearer "+token},body:JSON.stringify({child_branch:child.id,fruit_number:fEls[k].querySelector(".fruit-no").value,start_date:start,ripening_days:days,harvest_status:new Date()>=rd?"ready":"growing"})});
        }
      }
    }
    showToast("Record saved successfully","ok");
    closeModal();loadTrees();loadNotifications();
  }catch(e){showToast("Save failed — please try again","err")}
}

function loadUserInfo(){
  const username=localStorage.getItem("username")||"Admin";
  const role=localStorage.getItem("role")||"admin";
  const zone=localStorage.getItem("zone_name")||"";
  const nameEl=document.getElementById("userName");
  const roleEl=document.getElementById("userRole");
  const avEl=document.getElementById("avatarInitial");
  if(!nameEl||!roleEl)return;
  nameEl.textContent=username;
  roleEl.textContent=role==="admin"?"SUPER ADMIN":"WORKER · ZONE "+zone;
  avEl.textContent=username.charAt(0).toUpperCase();
}

loadUserInfo();
loadTrees();
loadNotifications();
setInterval(loadNotifications,5000);
</script>
</body>
</html>