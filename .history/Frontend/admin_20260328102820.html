<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>TreeOS — Dashboard</title>
  <link href="https://fonts.googleapis.com/css2?family=Cabinet+Grotesk:wght@400;500;700;800;900&family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@300;400;500&display=swap" rel="stylesheet">
  <style>
    :root {
      --night: #0D1108;
      --forest: #162010;
      --canopy: #1E2D17;
      --fern: #2A3D1E;
      --moss: #3B5C2A;
      --leaf: #5A8A3E;
      --mint: #7CB96A;
      --lime: #A8D88A;
      --mist: #D4EDBE;
      --fog: #EDF5E4;
      --cream: #F7FAF2;
      --gold: #C8A84B;
      --amber: #E8C96A;
      --honey: #F5DFA0;
      --rust: #B8422A;
      --clay: #D4613A;
      --sand: #E8A87A;
      --sky: #3A7BD5;
      --white: #FFFFFF;
      --text-1: #1A2612;
      --text-2: #3D5230;
      --text-3: #6B8054;
      --text-4: #9AAD7A;
      --border: rgba(58,92,42,0.12);
      --border-strong: rgba(58,92,42,0.22);
      --glow-green: 0 0 40px rgba(90,138,62,0.15);
      --glow-gold: 0 0 40px rgba(200,168,75,0.2);
      --r-sm: 10px;
      --r-md: 16px;
      --r-lg: 24px;
      --r-xl: 32px;
    }

    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

    body {
      font-family: 'Cabinet Grotesk', sans-serif;
      background: var(--cream);
      color: var(--text-1);
      min-height: 100vh;
      overflow-x: hidden;
    }

    /* ── NOISE TEXTURE OVERLAY ── */
    body::after {
      content: '';
      position: fixed; inset: 0; pointer-events: none; z-index: 9999;
      opacity: 0.025;
      background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)'/%3E%3C/svg%3E");
    }

    /* ══ SIDEBAR ══ */
    .sidebar {
      position: fixed; left: 0; top: 0; bottom: 0; width: 260px;
      background: var(--night);
      display: flex; flex-direction: column;
      z-index: 200;
      border-right: 1px solid rgba(255,255,255,0.04);
    }

    .sidebar::before {
      content: '';
      position: absolute; inset: 0;
      background: radial-gradient(ellipse 120% 50% at 50% 0%, rgba(90,138,62,0.12) 0%, transparent 60%);
      pointer-events: none;
    }

    .sidebar-brand {
      padding: 28px 24px 22px;
      border-bottom: 1px solid rgba(255,255,255,0.05);
      display: flex; align-items: center; gap: 14px;
      position: relative;
    }

    .brand-mark {
      width: 44px; height: 44px;
      background: linear-gradient(140deg, var(--leaf) 0%, var(--mint) 100%);
      border-radius: 13px;
      display: flex; align-items: center; justify-content: center;
      font-size: 22px;
      box-shadow: 0 4px 16px rgba(90,138,62,0.4), inset 0 1px 0 rgba(255,255,255,0.2);
      flex-shrink: 0;
    }

    .brand-name {
      font-family: 'Cabinet Grotesk', sans-serif;
      font-weight: 900;
      font-size: 22px;
      color: var(--white);
      letter-spacing: -0.5px;
      line-height: 1;
    }

    .brand-tag {
      font-family: 'JetBrains Mono', monospace;
      font-size: 9px;
      color: var(--mint);
      letter-spacing: 3px;
      text-transform: uppercase;
      margin-top: 3px;
      opacity: 0.7;
    }

    .sidebar-nav {
      flex: 1;
      padding: 20px 14px;
      display: flex; flex-direction: column; gap: 3px;
    }

    .nav-section-label {
      font-family: 'JetBrains Mono', monospace;
      font-size: 9px;
      letter-spacing: 2.5px;
      text-transform: uppercase;
      color: rgba(255,255,255,0.2);
      padding: 14px 10px 8px;
    }

    .nav-link {
      display: flex; align-items: center; gap: 11px;
      padding: 11px 12px;
      border-radius: var(--r-sm);
      color: rgba(255,255,255,0.45);
      font-size: 14px;
      font-weight: 600;
      cursor: pointer;
      text-decoration: none;
      transition: all 0.18s;
      position: relative;
    }

    .nav-link:hover {
      background: rgba(255,255,255,0.05);
      color: rgba(255,255,255,0.8);
    }

    .nav-link.active {
      background: linear-gradient(135deg, rgba(90,138,62,0.22) 0%, rgba(90,138,62,0.08) 100%);
      color: var(--mint);
      border: 1px solid rgba(90,138,62,0.2);
    }

    .nav-link.active::before {
      content: '';
      position: absolute; left: -14px; top: 50%;
      transform: translateY(-50%);
      width: 3px; height: 60%;
      background: var(--mint);
      border-radius: 0 3px 3px 0;
    }

    .nav-icon { font-size: 16px; flex-shrink: 0; }

    .sidebar-bottom {
      padding: 16px 14px 20px;
      border-top: 1px solid rgba(255,255,255,0.05);
    }

    .user-row {
      display: flex; align-items: center; gap: 11px;
      padding: 11px 12px;
      border-radius: var(--r-sm);
      cursor: pointer;
      transition: background 0.18s;
    }
    .user-row:hover { background: rgba(255,255,255,0.05); }

    .user-avatar {
      width: 36px; height: 36px; border-radius: 50%;
      background: linear-gradient(135deg, var(--gold), var(--amber));
      display: flex; align-items: center; justify-content: center;
      font-size: 14px; font-weight: 800; color: var(--night);
      flex-shrink: 0;
      box-shadow: 0 2px 8px rgba(200,168,75,0.35);
    }

    .user-name { font-size: 13.5px; font-weight: 700; color: var(--white); }
    .user-role { font-size: 11px; color: rgba(255,255,255,0.35); font-family: 'JetBrains Mono', monospace; margin-top: 1px; }

    /* ══ MAIN ══ */
    .main { margin-left: 260px; min-height: 100vh; }

    /* ══ TOPBAR ══ */
    .topbar {
      position: sticky; top: 0; z-index: 100;
      background: rgba(247,250,242,0.85);
      backdrop-filter: blur(16px) saturate(1.4);
      border-bottom: 1px solid var(--border);
      padding: 0 40px;
      height: 64px;
      display: flex; align-items: center; justify-content: space-between;
    }

    .breadcrumb {
      display: flex; align-items: center; gap: 6px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 12px; color: var(--text-3);
    }
    .bc-sep { opacity: 0.35; }
    .bc-cur { color: var(--leaf); font-weight: 500; }

    .topbar-right { display: flex; align-items: center; gap: 12px; }

    .search-box {
      display: flex; align-items: center; gap: 8px;
      background: var(--white);
      border: 1.5px solid var(--border);
      border-radius: 50px;
      padding: 8px 16px;
      transition: border-color 0.2s, box-shadow 0.2s;
    }
    .search-box:focus-within {
      border-color: var(--leaf);
      box-shadow: 0 0 0 3px rgba(90,138,62,0.08);
    }
    .search-box input {
      border: none; outline: none; background: transparent;
      font-family: 'Cabinet Grotesk', sans-serif;
      font-size: 13.5px; color: var(--text-1); width: 180px;
    }
    .search-box input::placeholder { color: var(--text-4); }
    .search-icon { color: var(--text-4); font-size: 14px; }

    .date-tag {
      font-family: 'JetBrains Mono', monospace;
      font-size: 11px; color: var(--text-3);
      background: var(--white);
      border: 1.5px solid var(--border);
      border-radius: 50px;
      padding: 7px 15px;
    }

    /* ══ CONTENT ══ */
    .content { padding: 36px 40px; }

    /* ══ PAGE HEADER ══ */
    .page-header {
      display: flex; align-items: flex-start; justify-content: space-between;
      margin-bottom: 36px; gap: 20px; flex-wrap: wrap;
    }

    .page-title {
      font-family: 'Instrument Serif', serif;
      font-size: 42px;
      color: var(--text-1);
      line-height: 1.05;
      letter-spacing: -1px;
    }
    .page-title em { color: var(--leaf); font-style: italic; }
    .page-sub { font-size: 14px; color: var(--text-3); margin-top: 5px; font-weight: 500; }

    .header-btns { display: flex; gap: 10px; flex-wrap: wrap; align-items: center; }

    .btn {
      font-family: 'Cabinet Grotesk', sans-serif;
      font-size: 13.5px; font-weight: 700;
      border: none; border-radius: var(--r-sm);
      padding: 10px 20px; cursor: pointer;
      display: flex; align-items: center; gap: 7px;
      transition: all 0.18s;
      white-space: nowrap;
    }
    .btn:hover { transform: translateY(-1.5px); }

    .btn-green {
      background: linear-gradient(135deg, var(--leaf) 0%, var(--mint) 100%);
      color: var(--white);
      box-shadow: 0 4px 14px rgba(90,138,62,0.3);
    }
    .btn-green:hover { box-shadow: 0 6px 20px rgba(90,138,62,0.45); }

    .btn-gold {
      background: linear-gradient(135deg, var(--gold) 0%, var(--amber) 100%);
      color: var(--night);
      box-shadow: 0 4px 14px rgba(200,168,75,0.3);
    }
    .btn-gold:hover { box-shadow: 0 6px 20px rgba(200,168,75,0.45); }

    .btn-purple {
      background: linear-gradient(135deg, #6B3FA0 0%, #9B59D4 100%);
      color: var(--white);
      box-shadow: 0 4px 14px rgba(107,63,160,0.3);
    }
    .btn-purple:hover { box-shadow: 0 6px 20px rgba(107,63,160,0.45); }

    .btn-teal {
      background: linear-gradient(135deg, #1A7A5E 0%, #24A87E 100%);
      color: var(--white);
      box-shadow: 0 4px 14px rgba(26,122,94,0.3);
    }
    .btn-teal:hover { box-shadow: 0 6px 20px rgba(26,122,94,0.45); }

    /* ══ STAT CARDS ══ */
    .stats-row { display: grid; grid-template-columns: repeat(3,1fr); gap: 16px; margin-bottom: 28px; }

    .stat-card {
      background: var(--white);
      border: 1.5px solid var(--border);
      border-radius: var(--r-lg);
      padding: 22px 24px;
      display: flex; align-items: center; gap: 18px;
      transition: transform 0.2s, box-shadow 0.2s;
      animation: fadeUp 0.5s ease both;
    }
    .stat-card:nth-child(1) { animation-delay: 0.05s; }
    .stat-card:nth-child(2) { animation-delay: 0.1s; }
    .stat-card:nth-child(3) { animation-delay: 0.15s; }
    .stat-card:hover { transform: translateY(-3px); box-shadow: 0 12px 32px rgba(26,38,18,0.08); }

    .stat-blob {
      width: 52px; height: 52px;
      border-radius: 14px;
      display: flex; align-items: center; justify-content: center;
      font-size: 24px; flex-shrink: 0;
    }
    .blob-green { background: linear-gradient(135deg, rgba(90,138,62,0.12), rgba(124,185,106,0.18)); }
    .blob-gold  { background: linear-gradient(135deg, rgba(200,168,75,0.12), rgba(232,201,106,0.18)); }
    .blob-sky   { background: linear-gradient(135deg, rgba(58,123,213,0.1), rgba(100,160,255,0.15)); }

    .stat-num { font-family: 'Instrument Serif', serif; font-size: 36px; color: var(--text-1); line-height: 1; }
    .stat-lbl { font-size: 12px; font-weight: 700; color: var(--text-3); text-transform: uppercase; letter-spacing: 0.8px; margin-top: 2px; }

    /* ══ SECTION ══ */
    .section { margin-bottom: 20px; animation: fadeUp 0.5s 0.2s ease both; }

    .section-head {
      display: flex; align-items: center; justify-content: space-between;
      margin-bottom: 16px;
    }

    .section-title {
      font-family: 'Cabinet Grotesk', sans-serif;
      font-size: 18px; font-weight: 800; color: var(--text-1);
      display: flex; align-items: center; gap: 8px;
    }

    .section-chip {
      font-family: 'JetBrains Mono', monospace;
      font-size: 11px; font-weight: 500;
      background: var(--fog);
      color: var(--leaf);
      border: 1.5px solid rgba(90,138,62,0.2);
      padding: 4px 12px; border-radius: 50px;
    }

    /* ══ CAT GRID ══ */
    .cat-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(155px, 1fr));
      gap: 14px;
    }

    .cat-card {
      background: var(--white);
      border: 1.5px solid var(--border);
      border-radius: var(--r-lg);
      padding: 20px 14px 16px;
      display: flex; flex-direction: column; align-items: center; gap: 10px;
      text-align: center;
      transition: all 0.22s;
      position: relative;
      overflow: hidden;
    }

    .cat-card::before {
      content: '';
      position: absolute; top: 0; left: 0; right: 0; height: 3px;
      background: linear-gradient(90deg, var(--leaf), var(--mint));
      opacity: 0;
      transition: opacity 0.22s;
    }
    .cat-card:hover { transform: translateY(-3px); box-shadow: 0 12px 32px rgba(26,38,18,0.08); border-color: rgba(90,138,62,0.25); }
    .cat-card:hover::before { opacity: 1; }

    .cat-img-wrap {
      width: 58px; height: 58px;
      border-radius: 16px;
      background: var(--fog);
      border: 1.5px solid var(--border);
      display: flex; align-items: center; justify-content: center;
      overflow: hidden;
    }
    .cat-img-wrap img { width: 72%; height: 72%; object-fit: contain; }
    .cat-fallback { font-size: 26px; }

    .cat-name { font-size: 13.5px; font-weight: 800; color: var(--text-1); line-height: 1.3; word-break: break-word; }
    .cat-count {
      font-family: 'JetBrains Mono', monospace;
      font-size: 10.5px; font-weight: 500;
      color: var(--leaf);
      background: rgba(90,138,62,0.08);
      border: 1px solid rgba(90,138,62,0.18);
      padding: 3px 11px; border-radius: 50px;
    }

    .cat-del {
      position: absolute; top: 8px; right: 8px;
      width: 26px; height: 26px;
      background: none; border: none; border-radius: 7px;
      cursor: pointer; font-size: 13px; color: var(--text-4);
      display: flex; align-items: center; justify-content: center;
      opacity: 0; transition: all 0.15s;
    }
    .cat-card:hover .cat-del { opacity: 1; }
    .cat-del:hover { background: rgba(184,66,42,0.1); color: var(--rust); }

    /* ══ ZONE TABLE ══ */
    .zone-panel {
      background: var(--white);
      border: 1.5px solid var(--border);
      border-radius: var(--r-lg);
      overflow: hidden;
    }

    .zone-panel-head {
      display: flex; align-items: center; justify-content: space-between;
      padding: 18px 22px;
      border-bottom: 1px solid var(--border);
      background: var(--fog);
    }

    .plant-section { margin-bottom: 0; }

    .plant-label {
      font-family: 'JetBrains Mono', monospace;
      font-size: 10px; font-weight: 500;
      text-transform: uppercase; letter-spacing: 2px;
      color: var(--text-4);
      padding: 14px 22px 10px;
      border-top: 1px solid var(--border);
      display: flex; align-items: center; gap: 6px;
    }
    .plant-section:first-child .plant-label { border-top: none; }

    .zone-row {
      display: flex; align-items: center; justify-content: space-between;
      padding: 12px 22px;
      border-radius: 0;
      cursor: pointer;
      transition: background 0.15s;
      border-top: 1px solid var(--border);
    }
    .zone-row:hover { background: var(--fog); }

    .zone-name { font-size: 14px; font-weight: 700; color: var(--text-1); display: flex; align-items: center; gap: 8px; }
    .zone-badge {
      font-family: 'JetBrains Mono', monospace;
      font-size: 11px; font-weight: 500;
      background: rgba(90,138,62,0.08);
      color: var(--leaf); border: 1px solid rgba(90,138,62,0.18);
      padding: 3px 12px; border-radius: 50px;
    }
    .zone-chevron { color: var(--text-4); font-size: 12px; transition: transform 0.2s; }

    .worker-panel {
      display: none; flex-direction: column; gap: 6px;
      padding: 8px 22px 14px;
      background: rgba(237,245,228,0.35);
      border-top: 1px solid var(--border);
    }
    .worker-panel.open { display: flex; }

    .worker-row {
      display: flex; align-items: center; gap: 10px;
      padding: 10px 14px;
      background: var(--white);
      border-radius: var(--r-sm);
      border: 1.5px solid var(--border);
      border-left: 3px solid var(--mint);
      transition: border-color 0.15s;
    }
    .worker-row:hover { border-color: var(--leaf); border-left-color: var(--leaf); }

    .w-avatar {
      width: 34px; height: 34px; border-radius: 50%;
      background: linear-gradient(135deg, var(--gold), var(--amber));
      display: flex; align-items: center; justify-content: center;
      font-size: 13px; font-weight: 800; color: var(--night);
      flex-shrink: 0;
    }
    .w-name { font-size: 13.5px; font-weight: 700; color: var(--text-1); }
    .w-role { font-size: 11px; color: var(--text-3); font-family: 'JetBrains Mono', monospace; }
    .w-organ {
      margin-left: auto;
      font-size: 11px; font-weight: 700; color: var(--leaf);
      background: rgba(90,138,62,0.08); border: 1px solid rgba(90,138,62,0.18);
      padding: 3px 11px; border-radius: 50px; white-space: nowrap;
    }
    .no-workers { font-size: 13px; color: var(--text-4); font-style: italic; padding: 4px; }

    .empty-state { text-align: center; padding: 36px; color: var(--text-3); font-size: 14px; }

    /* ══ MODAL ══ */
    .modal {
      display: none; position: fixed; inset: 0;
      background: rgba(13,17,8,0.6);
      backdrop-filter: blur(8px);
      z-index: 1000; align-items: center; justify-content: center; padding: 20px;
    }
    .modal.open { display: flex; animation: backdropIn 0.25s ease; }

    .modal-box {
      background: var(--white);
      border-radius: var(--r-xl);
      width: 100%; max-width: 440px;
      padding: 36px;
      box-shadow: 0 32px 80px rgba(13,17,8,0.25);
      position: relative;
      animation: modalPop 0.32s cubic-bezier(0.34,1.56,0.64,1);
      max-height: 90vh; overflow-y: auto;
    }

    .modal-close {
      position: absolute; top: 20px; right: 20px;
      width: 32px; height: 32px;
      background: var(--fog); border: none; border-radius: 9px;
      cursor: pointer; font-size: 15px;
      display: flex; align-items: center; justify-content: center;
      color: var(--text-3); transition: all 0.15s;
    }
    .modal-close:hover { background: rgba(184,66,42,0.1); color: var(--rust); }

    .modal-icon-ring {
      width: 54px; height: 54px; border-radius: 16px;
      display: flex; align-items: center; justify-content: center;
      font-size: 26px; margin-bottom: 16px;
    }

    .modal-title {
      font-family: 'Instrument Serif', serif;
      font-size: 28px; color: var(--text-1);
      letter-spacing: -0.5px; line-height: 1.15;
    }
    .modal-sub { font-size: 13px; color: var(--text-3); margin-top: 4px; margin-bottom: 28px; font-weight: 500; }

    .form-group { margin-bottom: 18px; }
    .form-label {
      display: block; font-size: 11px; font-weight: 800;
      text-transform: uppercase; letter-spacing: 1px;
      color: var(--text-3); margin-bottom: 8px;
      font-family: 'JetBrains Mono', monospace;
    }

    .form-input, .form-select {
      width: 100%; font-family: 'Cabinet Grotesk', sans-serif;
      font-size: 14px; color: var(--text-1);
      background: var(--fog); border: 1.5px solid var(--border);
      border-radius: var(--r-sm); padding: 12px 15px; outline: none;
      transition: border-color 0.2s, box-shadow 0.2s, background 0.2s;
    }
    .form-input:focus, .form-select:focus {
      border-color: var(--leaf);
      background: var(--white);
      box-shadow: 0 0 0 3px rgba(90,138,62,0.1);
    }
    .form-input::placeholder { color: var(--text-4); }

    .form-select {
      appearance: none; cursor: pointer;
      background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='10' height='6' viewBox='0 0 10 6'%3E%3Cpath d='M1 1l4 4 4-4' stroke='%236B8054' stroke-width='1.5' fill='none' stroke-linecap='round'/%3E%3C/svg%3E");
      background-repeat: no-repeat; background-position: right 14px center;
      background-color: var(--fog);
      padding-right: 36px;
    }

    /* ── IMAGE UPLOAD ── */
    .upload-zone {
      border: 2px dashed var(--border-strong);
      border-radius: var(--r-md);
      padding: 28px 20px;
      text-align: center;
      cursor: pointer;
      transition: all 0.2s;
      position: relative;
      background: var(--fog);
    }
    .upload-zone:hover, .upload-zone.drag-over {
      border-color: var(--leaf);
      background: rgba(90,138,62,0.05);
    }
    .upload-zone input[type="file"] {
      position: absolute; inset: 0; opacity: 0; cursor: pointer; width: 100%; height: 100%;
    }

    .upload-icon { font-size: 36px; margin-bottom: 10px; }
    .upload-label { font-size: 13.5px; font-weight: 700; color: var(--text-2); }
    .upload-hint { font-size: 11.5px; color: var(--text-4); margin-top: 3px; }

    .upload-preview {
      display: none;
      align-items: center; gap: 14px;
      background: var(--white);
      border: 1.5px solid var(--border);
      border-radius: var(--r-md);
      padding: 14px 16px;
      margin-top: 12px;
    }
    .upload-preview.show { display: flex; }

    .preview-img-box {
      width: 52px; height: 52px;
      border-radius: 12px;
      background: var(--fog);
      border: 1.5px solid var(--border);
      display: flex; align-items: center; justify-content: center;
      overflow: hidden; flex-shrink: 0;
    }
    .preview-img-box img { width: 80%; height: 80%; object-fit: contain; }

    .preview-info { flex: 1; min-width: 0; }
    .preview-name { font-size: 13px; font-weight: 700; color: var(--text-1); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .preview-size { font-size: 11px; color: var(--text-4); font-family: 'JetBrains Mono', monospace; }

    .preview-remove {
      width: 28px; height: 28px; border-radius: 8px;
      background: rgba(184,66,42,0.08);
      border: none; cursor: pointer; font-size: 13px;
      color: var(--rust); display: flex; align-items: center; justify-content: center;
      transition: background 0.15s;
    }
    .preview-remove:hover { background: rgba(184,66,42,0.18); }

    .modal-actions { display: flex; gap: 10px; margin-top: 28px; }

    .btn-save {
      font-family: 'Cabinet Grotesk', sans-serif;
      font-size: 14px; font-weight: 800;
      color: var(--white); border: none; border-radius: var(--r-sm);
      padding: 13px 28px; cursor: pointer; flex: 1; transition: all 0.18s;
    }
    .btn-save:hover { transform: translateY(-1.5px); filter: brightness(1.07); }

    .btn-cancel {
      font-family: 'Cabinet Grotesk', sans-serif;
      font-size: 14px; font-weight: 700;
      background: var(--fog); color: var(--text-2);
      border: 1.5px solid var(--border);
      border-radius: var(--r-sm); padding: 13px 22px; cursor: pointer; transition: all 0.18s;
    }
    .btn-cancel:hover { background: rgba(184,66,42,0.06); color: var(--rust); border-color: rgba(184,66,42,0.2); }

    /* ══ TOAST ══ */
    .toast-stack { position: fixed; bottom: 28px; right: 28px; display: flex; flex-direction: column-reverse; gap: 10px; z-index: 9000; pointer-events: none; }

    .toast {
      pointer-events: all; display: flex; align-items: flex-start; gap: 12px;
      min-width: 300px; max-width: 380px;
      padding: 14px 16px 12px;
      border-radius: var(--r-md); border: 1.5px solid transparent;
      position: relative; overflow: hidden;
      animation: toastIn 0.38s cubic-bezier(0.34,1.56,0.64,1) both;
      cursor: pointer;
    }
    .toast.out { animation: toastOut 0.28s ease forwards; }

    .toast-bar { position: absolute; bottom: 0; left: 0; height: 2.5px; border-radius: 0 0 0 12px; animation: toastTick linear forwards; }
    .toast-ico { width: 34px; height: 34px; border-radius: 10px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
    .toast-body { flex: 1; }
    .toast-title { font-size: 13.5px; font-weight: 800; margin-bottom: 2px; }
    .toast-msg   { font-size: 12.5px; opacity: 0.75; line-height: 1.5; }
    .toast-x { width: 22px; height: 22px; border-radius: 6px; border: none; background: transparent; cursor: pointer; display: flex; align-items: center; justify-content: center; opacity: 0.45; transition: opacity 0.15s; font-size: 12px; }
    .toast-x:hover { opacity: 1; }

    .toast-success { background: linear-gradient(135deg,#edf7e9,#e3f2dc); border-color: rgba(90,138,62,0.25); box-shadow: 0 10px 30px rgba(90,138,62,0.15); }
    .toast-success .toast-ico { background: linear-gradient(135deg,var(--leaf),var(--mint)); }
    .toast-success .toast-title { color: var(--leaf); }
    .toast-success .toast-bar { background: linear-gradient(90deg,var(--leaf),var(--mint)); }
    .toast-success .toast-x { color: var(--leaf); }

    .toast-error { background: linear-gradient(135deg,#fdf2ef,#fae5df); border-color: rgba(184,66,42,0.25); box-shadow: 0 10px 30px rgba(184,66,42,0.15); }
    .toast-error .toast-ico { background: linear-gradient(135deg,var(--rust),var(--clay)); }
    .toast-error .toast-title { color: var(--rust); }
    .toast-error .toast-bar { background: linear-gradient(90deg,var(--rust),var(--clay)); }
    .toast-error .toast-x { color: var(--rust); }

    .toast-warning { background: linear-gradient(135deg,#fdf8ec,#faf0d4); border-color: rgba(200,168,75,0.3); box-shadow: 0 10px 30px rgba(200,168,75,0.15); }
    .toast-warning .toast-ico { background: linear-gradient(135deg,var(--gold),var(--amber)); }
    .toast-warning .toast-title { color: #8A6210; }
    .toast-warning .toast-bar { background: linear-gradient(90deg,var(--gold),var(--amber)); }
    .toast-warning .toast-x { color: #8A6210; }

    /* ══ CONFIRM ══ */
    .confirm-overlay {
      display: none; position: fixed; inset: 0;
      background: rgba(13,17,8,0.65); backdrop-filter: blur(8px);
      z-index: 8000; align-items: center; justify-content: center; padding: 20px;
    }
    .confirm-overlay.open { display: flex; animation: backdropIn 0.25s ease; }

    .confirm-card {
      background: var(--white); border-radius: var(--r-xl);
      width: 100%; max-width: 400px;
      box-shadow: 0 32px 80px rgba(13,17,8,0.25);
      overflow: hidden;
      animation: modalPop 0.35s cubic-bezier(0.34,1.56,0.64,1);
    }

    .confirm-stripe { height: 4px; }
    .stripe-warn { background: linear-gradient(90deg, var(--gold), var(--amber), var(--gold)); background-size: 200%; animation: shimmer 2s linear infinite; }
    .stripe-danger { background: linear-gradient(90deg, var(--rust), var(--clay), var(--rust)); background-size: 200%; animation: shimmer 2s linear infinite; }

    .confirm-body { padding: 30px 30px 24px; }
    .confirm-icon {
      width: 56px; height: 56px; border-radius: 16px;
      display: flex; align-items: center; justify-content: center;
      font-size: 26px; margin-bottom: 18px;
    }
    .icon-warn   { background: linear-gradient(135deg, var(--gold), var(--amber)); box-shadow: 0 6px 20px rgba(200,168,75,0.35); }
    .icon-danger { background: linear-gradient(135deg, var(--rust), var(--clay)); box-shadow: 0 6px 20px rgba(184,66,42,0.35); }

    .confirm-title { font-family: 'Instrument Serif', serif; font-size: 24px; color: var(--text-1); margin-bottom: 8px; }
    .confirm-msg { font-size: 13.5px; color: var(--text-3); line-height: 1.65; font-weight: 500; }

    .confirm-footer { padding: 0 24px 24px; display: flex; gap: 10px; }

    .confirm-ok {
      flex: 1; font-family: 'Cabinet Grotesk', sans-serif;
      font-size: 14px; font-weight: 800;
      border: none; border-radius: 12px; padding: 13px 20px; cursor: pointer; transition: all 0.18s;
    }
    .confirm-ok:hover { transform: translateY(-1.5px); filter: brightness(1.08); }
    .ok-warn   { background: linear-gradient(135deg, var(--gold), var(--amber)); color: var(--night); box-shadow: 0 4px 14px rgba(200,168,75,0.35); }
    .ok-danger { background: linear-gradient(135deg, var(--rust), var(--clay)); color: var(--white); box-shadow: 0 4px 14px rgba(184,66,42,0.35); }

    .confirm-cancel {
      font-family: 'Cabinet Grotesk', sans-serif; font-size: 14px; font-weight: 700;
      background: var(--fog); color: var(--text-2);
      border: 1.5px solid var(--border); border-radius: 12px;
      padding: 13px 22px; cursor: pointer; transition: all 0.18s;
    }
    .confirm-cancel:hover { background: rgba(184,66,42,0.06); color: var(--rust); }

    /* ══ ANIMATIONS ══ */
    @keyframes fadeUp    { from { opacity:0; transform:translateY(18px); } to { opacity:1; transform:translateY(0); } }
    @keyframes backdropIn { from { opacity:0; } to { opacity:1; } }
    @keyframes modalPop  { from { opacity:0; transform:translateY(28px) scale(0.96); } to { opacity:1; transform:translateY(0) scale(1); } }
    @keyframes toastIn   { from { opacity:0; transform:translateX(42px) scale(0.9); } to { opacity:1; transform:translateX(0) scale(1); } }
    @keyframes toastOut  { from { opacity:1; transform:translateX(0); max-height:120px; } to { opacity:0; transform:translateX(50px); max-height:0; padding:0; } }
    @keyframes toastTick { from { width:100%; } to { width:0%; } }
    @keyframes shimmer   { from { background-position: 200% center; } to { background-position: -200% center; } }

    ::-webkit-scrollbar { width: 5px; height: 5px; }
    ::-webkit-scrollbar-thumb { background: rgba(58,92,42,0.2); border-radius: 3px; }
    ::-webkit-scrollbar-thumb:hover { background: rgba(58,92,42,0.35); }

    .search-hidden { display: none !important; }

    @media (max-width: 900px) {
      .sidebar { width: 66px; }
      .brand-name, .brand-tag, .nav-link span:not(.nav-icon), .user-name, .user-role { display: none; }
      .main { margin-left: 66px; }
      .stats-row { grid-template-columns: repeat(2,1fr); }
    }
  </style>
</head>
<body>

<!-- ══ SIDEBAR ══ -->
<aside class="sidebar">
  <div class="sidebar-brand">
    <div class="brand-mark">🌳</div>
    <div>
      <div class="brand-name">TreeOS</div>
      <div class="brand-tag">Management</div>
    </div>
  </div>
  <nav class="sidebar-nav">
    <div class="nav-section-label">Main</div>
    <a href="admin.html" class="nav-link active"><span class="nav-icon">📊</span><span>Dashboard</span></a>
    <a href="tree.html"  class="nav-link"><span class="nav-icon">🌳</span><span>Trees</span></a>
    <a href="user.html"  class="nav-link"><span class="nav-icon">👤</span><span>Users</span></a>
  </nav>
  <div class="sidebar-bottom">
    <div class="user-row" onclick="handleLogout()">
      <div class="user-avatar">A</div>
      <div>
        <div class="user-name" id="userName">Loading…</div>
        <div class="user-role" id="userRole">Loading…</div>
      </div>
    </div>
  </div>
</aside>

<!-- ══ MAIN ══ -->
<div class="main">

  <!-- TOPBAR -->
  <div class="topbar">
    <div class="breadcrumb">
      <span>TreeOS</span>
      <span class="bc-sep"> / </span>
      <span>System</span>
      <span class="bc-sep"> / </span>
      <span class="bc-cur">Dashboard</span>
    </div>
    <div class="topbar-right">
      <div class="search-box">
        <span class="search-icon">🔍</span>
        <input type="text" id="searchInput" placeholder="Search zones, categories…">
      </div>
      <div class="date-tag" id="datePill">—</div>
    </div>
  </div>

  <!-- CONTENT -->
  <div class="content">

    <!-- PAGE HEADER -->
    <div class="page-header">
      <div>
        <h1 class="page-title">Admin <em>Dashboard</em></h1>
        <p class="page-sub">Real-time overview of your plantation system</p>
      </div>
      <div class="header-btns">
        <button class="btn btn-teal" onclick="openCategoryModal()"><span>＋</span> Add Category</button>
        <button class="btn btn-purple" onclick="openOrganModal()"><span>＋</span> Add Organ</button>
        <button class="btn btn-gold" onclick="openZoneModal()"><span>＋</span> Add Zone</button>
      </div>
    </div>

    <!-- STATS -->
    <div class="stats-row">
      <div class="stat-card">
        <div class="stat-blob blob-sky">👤</div>
        <div>
          <div class="stat-num" id="userCount">—</div>
          <div class="stat-lbl">Users</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-blob blob-gold">📍</div>
        <div>
          <div class="stat-num" id="zoneCount">—</div>
          <div class="stat-lbl">Zones</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-blob blob-green">🌳</div>
        <div>
          <div class="stat-num" id="treeCount">—</div>
          <div class="stat-lbl">Trees</div>
        </div>
      </div>
    </div>

    <!-- CATEGORIES -->
    <div class="section">
      <div class="section-head">
        <div class="section-title">🌿 Tree Categories</div>
        <span class="section-chip" id="catChip">— types</span>
      </div>
      <div id="categoryBox"><div class="empty-state">Loading…</div></div>
    </div>

    <!-- ZONES -->
    <div class="section">
      <div class="section-head">
        <div class="section-title">📍 Zones</div>
        <span class="section-chip" id="zoneChip">— zones</span>
      </div>
      <div class="zone-panel" id="zoneBox">
        <div class="empty-state">Loading…</div>
      </div>
    </div>

  </div>
</div>

<!-- ══ MODAL: ADD CATEGORY ══ -->
<div id="categoryModal" class="modal">
  <div class="modal-box">
    <button class="modal-close" onclick="closeCategoryModal()">✕</button>
    <div class="modal-icon-ring" style="background:linear-gradient(135deg,#1A7A5E,#24A87E);box-shadow:0 6px 20px rgba(26,122,94,0.3);">🌿</div>
    <div class="modal-title">Add Category</div>
    <div class="modal-sub">Create a new tree category with a name and icon image</div>

    <div class="form-group">
      <label class="form-label">Category Name</label>
      <input class="form-input" type="text" id="categoryName" placeholder="e.g. Durian, Mango, Rambutan">
    </div>

    <div class="form-group">
      <label class="form-label">Category Icon</label>
      <div class="upload-zone" id="uploadZone">
        <input type="file" id="iconFileInput" accept="image/*" onchange="handleImageUpload(event)">
        <div class="upload-icon">🖼️</div>
        <div class="upload-label">Click to upload or drag & drop</div>
        <div class="upload-hint">PNG, JPG, SVG, WEBP · Transparent PNG works best</div>
      </div>
      <div class="upload-preview" id="uploadPreview">
        <div class="preview-img-box">
          <img id="previewImg" src="" alt="preview">
        </div>
        <div class="preview-info">
          <div class="preview-name" id="previewName">—</div>
          <div class="preview-size" id="previewSize">—</div>
        </div>
        <button class="preview-remove" onclick="clearImage()" title="Remove image">✕</button>
      </div>
    </div>

    <div class="modal-actions">
      <button class="btn-save" style="background:linear-gradient(135deg,#1A7A5E,#24A87E);box-shadow:0 4px 14px rgba(26,122,94,0.3);" onclick="saveCategory()">Add Category</button>
      <button class="btn-cancel" onclick="closeCategoryModal()">Cancel</button>
    </div>
  </div>
</div>

<!-- ══ MODAL: ADD ZONE ══ -->
<div id="zoneModal" class="modal">
  <div class="modal-box">
    <button class="modal-close" onclick="closeZoneModal()">✕</button>
    <div class="modal-icon-ring" style="background:linear-gradient(135deg,var(--gold),var(--amber));box-shadow:0 6px 20px rgba(200,168,75,0.3);">🗺️</div>
    <div class="modal-title">Add Zone</div>
    <div class="modal-sub">Create a zone and link it to a plantation</div>

    <div class="form-group">
      <label class="form-label">Zone Name</label>
      <input class="form-input" type="text" id="zoneName" placeholder="e.g. A, B, North-1">
    </div>
    <div class="form-group">
      <label class="form-label">Plantation</label>
      <select class="form-select" id="zonePlantation">
        <option value="">Select Plantation…</option>
      </select>
    </div>

    <div class="modal-actions">
      <button class="btn-save" style="background:linear-gradient(135deg,var(--gold),var(--amber));color:var(--night);box-shadow:0 4px 14px rgba(200,168,75,0.3);" onclick="saveZone()">Add Zone</button>
      <button class="btn-cancel" onclick="closeZoneModal()">Cancel</button>
    </div>
  </div>
</div>

<!-- ══ MODAL: ADD ORGAN ══ -->
<div id="organModal" class="modal">
  <div class="modal-box">
    <button class="modal-close" onclick="closeOrganModal()">✕</button>
    <div class="modal-icon-ring" style="background:linear-gradient(135deg,#6B3FA0,#9B59D4);box-shadow:0 6px 20px rgba(107,63,160,0.3);">🏷️</div>
    <div class="modal-title">Add Organ</div>
    <div class="modal-sub">Define a new organ or work position</div>

    <div class="form-group">
      <label class="form-label">Organ Name</label>
      <input class="form-input" type="text" id="organName" placeholder="e.g. Pruning, Harvest, Spraying">
    </div>

    <div class="modal-actions">
      <button class="btn-save" style="background:linear-gradient(135deg,#6B3FA0,#9B59D4);box-shadow:0 4px 14px rgba(107,63,160,0.3);" onclick="saveOrgan()">Add Organ</button>
      <button class="btn-cancel" onclick="closeOrganModal()">Cancel</button>
    </div>
  </div>
</div>

<!-- TOAST STACK -->
<div class="toast-stack" id="toastStack"></div>

<!-- CONFIRM: LOGOUT -->
<div class="confirm-overlay" id="confirmLogout">
  <div class="confirm-card">
    <div class="confirm-stripe stripe-warn"></div>
    <div class="confirm-body">
      <div class="confirm-icon icon-warn">⚠️</div>
      <div class="confirm-title">Sign Out</div>
      <div class="confirm-msg">You are about to sign out of TreeOS. Any unsaved changes will be lost.</div>
    </div>
    <div class="confirm-footer">
      <button class="confirm-ok ok-warn" onclick="doLogout()">Yes, Sign Out</button>
      <button class="confirm-cancel" onclick="document.getElementById('confirmLogout').classList.remove('open')">Cancel</button>
    </div>
  </div>
</div>

<!-- CONFIRM: DELETE CATEGORY -->
<div class="confirm-overlay" id="confirmDeleteCat">
  <div class="confirm-card">
    <div class="confirm-stripe stripe-danger"></div>
    <div class="confirm-body">
      <div class="confirm-icon icon-danger">🗑️</div>
      <div class="confirm-title">Delete Category</div>
      <div class="confirm-msg" id="deleteCatMsg">Are you sure you want to delete this category?</div>
    </div>
    <div class="confirm-footer">
      <button class="confirm-ok ok-danger" onclick="confirmDeleteCategory()">Yes, Delete</button>
      <button class="confirm-cancel" onclick="document.getElementById('confirmDeleteCat').classList.remove('open')">Cancel</button>
    </div>
  </div>
</div>

<script>
  /* ── INIT ── */
  document.getElementById('datePill').textContent =
    new Date().toLocaleDateString('en-GB', { weekday:'short', day:'numeric', month:'short', year:'numeric' });

  const token = localStorage.getItem("access");
  const API   = "http://127.0.0.1:8000/api";

  let allUsers = [], allZones = [], allTrees = [], allCategories = [];
  let pendingDeleteCatId = null;
  let uploadedImageBase64 = null;

  function authFetch(url, opts = {}) {
    return fetch(url, {
      ...opts,
      headers: { "Authorization": "Bearer " + token, "Content-Type": "application/json", ...(opts.headers||{}) }
    });
  }

  function authFetchFormData(url, formData) {
    return fetch(url, {
      method: "POST",
      headers: { "Authorization": "Bearer " + token },
      body: formData
    });
  }

  /* ── IMAGE UPLOAD ── */
  function handleImageUpload(e) {
    const file = e.target.files[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onload = (ev) => {
      uploadedImageBase64 = ev.target.result;
      document.getElementById('previewImg').src = uploadedImageBase64;
      document.getElementById('previewName').textContent = file.name;
      document.getElementById('previewSize').textContent = (file.size / 1024).toFixed(1) + ' KB';
      document.getElementById('uploadPreview').classList.add('show');
    };
    reader.readAsDataURL(file);
  }

  function clearImage() {
    uploadedImageBase64 = null;
    document.getElementById('iconFileInput').value = '';
    document.getElementById('uploadPreview').classList.remove('show');
    document.getElementById('previewImg').src = '';
  }

  /* Drag-and-drop zone */
  const uploadZone = document.getElementById('uploadZone');
  uploadZone.addEventListener('dragover', e => { e.preventDefault(); uploadZone.classList.add('drag-over'); });
  uploadZone.addEventListener('dragleave', () => uploadZone.classList.remove('drag-over'));
  uploadZone.addEventListener('drop', e => {
    e.preventDefault();
    uploadZone.classList.remove('drag-over');
    const file = e.dataTransfer.files[0];
    if (file && file.type.startsWith('image/')) {
      const dt = new DataTransfer();
      dt.items.add(file);
      document.getElementById('iconFileInput').files = dt.files;
      handleImageUpload({ target: { files: [file] } });
    }
  });

  /* ── TOAST ── */
  const T_ICONS = {
    success: `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>`,
    error:   `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>`,
    warning: `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/></svg>`
  };
  const T_TITLES = { success:'Success', error:'Error', warning:'Warning' };

  function showToast(msg, type='success', title=null, dur=3800) {
    const stack = document.getElementById('toastStack');
    const el = document.createElement('div');
    el.className = `toast toast-${type}`;
    el.innerHTML = `
      <div class="toast-ico">${T_ICONS[type]}</div>
      <div class="toast-body">
        <div class="toast-title">${title||T_TITLES[type]}</div>
        <div class="toast-msg">${msg}</div>
      </div>
      <button class="toast-x" onclick="dismissToast(this.closest('.toast'))">✕</button>
      <div class="toast-bar" style="animation-duration:${dur}ms;"></div>`;
    el.onclick = e => { if(!e.target.classList.contains('toast-x')) dismissToast(el); };
    stack.appendChild(el);
    el._t = setTimeout(()=>dismissToast(el), dur);
  }

  function dismissToast(el) {
    if(!el||el.classList.contains('out')) return;
    clearTimeout(el._t); el.classList.add('out');
    setTimeout(()=>el.remove(), 300);
  }

  /* ── CONFIRM (logout) ── */
  function handleLogout() { document.getElementById('confirmLogout').classList.add('open'); }
  function doLogout() { localStorage.removeItem("access"); window.location.href = "login.html"; }
  document.getElementById('confirmLogout').addEventListener('click', function(e){ if(e.target===this) this.classList.remove('open'); });
  document.getElementById('confirmDeleteCat').addEventListener('click', function(e){ if(e.target===this) this.classList.remove('open'); });

  /* ── CATEGORY MODAL ── */
  function openCategoryModal() {
    clearImage();
    document.getElementById("categoryName").value='';
    document.getElementById("categoryModal").classList.add('open');
    document.getElementById("categoryModal").style.display='flex';
  }
  function closeCategoryModal() {
    document.getElementById("categoryModal").style.display='none';
    document.getElementById("categoryModal").classList.remove('open');
  }
  document.getElementById("categoryModal").addEventListener('click', function(e){ if(e.target===this) closeCategoryModal(); });

  async function saveCategory() {
    const name = document.getElementById("categoryName").value.trim();
    if (!name) { showToast('Please enter a category name.','warning','Missing Name'); return; }
    if (!uploadedImageBase64) { showToast('Please upload an icon image.','warning','Missing Icon'); return; }

    try {
      const res = await authFetch(`${API}/tree-categories/`, {
        method: "POST",
        body: JSON.stringify({ name, icon: uploadedImageBase64 })
      });
      if (res.ok) {
        showToast(`Category "${name}" created successfully.`,'success','Category Added');
        closeCategoryModal();
        loadDashboard();
      } else {
        const err = await res.json();
        showToast(err.detail || err.name?.[0] || 'Could not create category.','error','Failed');
      }
    } catch(e) {
      showToast('Unable to reach the server.','error','Connection Error');
    }
  }

  function askDeleteCategory(id, name) {
    pendingDeleteCatId = id;
    document.getElementById('deleteCatMsg').textContent = `Are you sure you want to delete "${name}"? This action cannot be undone.`;
    document.getElementById('confirmDeleteCat').classList.add('open');
  }

  async function confirmDeleteCategory() {
    if (!pendingDeleteCatId) return;
    document.getElementById('confirmDeleteCat').classList.remove('open');
    try {
      const res = await authFetch(`${API}/tree-categories/${pendingDeleteCatId}/`,{method:"DELETE"});
      if(res.ok||res.status===204) { showToast('Category deleted.','success','Deleted'); loadDashboard(); }
      else showToast('Could not delete category.','error','Failed');
    } catch(e) { showToast('Unable to reach the server.','error','Connection Error'); }
    pendingDeleteCatId = null;
  }

  /* ── ZONE MODAL ── */
  function openZoneModal() {
    document.getElementById("zoneName").value='';
    document.getElementById("zoneModal").classList.add('open');
    document.getElementById("zoneModal").style.display='flex';
    loadPlantationsForZone();
  }
  function closeZoneModal() {
    document.getElementById("zoneModal").style.display='none';
    document.getElementById("zoneModal").classList.remove('open');
  }
  document.getElementById("zoneModal").addEventListener('click', function(e){ if(e.target===this) closeZoneModal(); });

  async function loadPlantationsForZone() {
    try {
      const res = await authFetch(`${API}/tree-categories/`);
      const data = await res.json();
      const sel = document.getElementById("zonePlantation");
      sel.innerHTML = `<option value="">Select Plantation…</option>`;
      data.forEach(p => sel.innerHTML += `<option value="${p.id}">${p.name}</option>`);
    } catch(e){}
  }

  async function saveZone() {
    const name = document.getElementById("zoneName").value.trim();
    const plantation = document.getElementById("zonePlantation").value;
    if (!name)       { showToast('Please enter a zone name.','warning','Missing Name'); return; }
    if (!plantation) { showToast('Please select a plantation.','warning','Missing Plantation'); return; }
    try {
      const res = await authFetch(`${API}/zones/`,{method:"POST",body:JSON.stringify({name,plantation})});
      if(res.ok) { showToast(`Zone "${name}" created.`,'success','Zone Added'); closeZoneModal(); loadDashboard(); }
      else { const err=await res.json(); showToast(err.detail||err.name?.[0]||'Could not create zone.','error','Failed'); }
    } catch(e) { showToast('Unable to reach the server.','error','Connection Error'); }
  }

  /* ── ORGAN MODAL ── */
  function openOrganModal() {
    document.getElementById("organName").value='';
    document.getElementById("organModal").classList.add('open');
    document.getElementById("organModal").style.display='flex';
  }
  function closeOrganModal() {
    document.getElementById("organModal").style.display='none';
    document.getElementById("organModal").classList.remove('open');
  }
  document.getElementById("organModal").addEventListener('click', function(e){ if(e.target===this) closeOrganModal(); });

  async function saveOrgan() {
    const name = document.getElementById("organName").value.trim();
    if (!name) { showToast('Please enter an organ name.','warning','Missing Name'); return; }
    try {
      const res = await authFetch(`${API}/organs/`,{method:"POST",body:JSON.stringify({name})});
      if(res.ok) { showToast(`Organ "${name}" created.`,'success','Organ Added'); closeOrganModal(); }
      else { const err=await res.json(); showToast(err.detail||err.name?.[0]||'Could not create organ.','error','Failed'); }
    } catch(e) { showToast('Unable to reach the server.','error','Connection Error'); }
  }

  /* ── SEARCH ── */
  document.getElementById('searchInput').addEventListener('input', function(){
    const q = this.value.trim().toLowerCase();
    document.querySelectorAll('#categoryBox .cat-card').forEach(c=>{
      c.classList.toggle('search-hidden', !!q && !c.querySelector('.cat-name').textContent.toLowerCase().includes(q));
    });
    document.querySelectorAll('#zoneBox .plant-section').forEach(sec=>{
      let any=false;
      sec.querySelectorAll('.zone-row').forEach(row=>{
        const nm=row.querySelector('.zone-name').textContent.toLowerCase();
        const wp=row.nextElementSibling;
        const show=!q||nm.includes(q);
        row.classList.toggle('search-hidden',!show);
        if(wp&&wp.classList.contains('worker-panel')) wp.classList.toggle('search-hidden',!show);
        if(show) any=true;
      });
      sec.classList.toggle('search-hidden',!any&&!!q);
    });
  });

  /* ── ANIMATE ── */
  function animCount(el, target) {
    let n=0, step=Math.ceil(target/28);
    const iv=setInterval(()=>{ n=Math.min(n+step,target); el.textContent=n; if(n>=target) clearInterval(iv); },28);
  }

  /* ── DASHBOARD ── */
  async function loadDashboard() {
    try {
      const [users,zones,trees,cats] = await Promise.all([
        authFetch(`${API}/users/`).then(r=>r.json()),
        authFetch(`${API}/zones/`).then(r=>r.json()),
        authFetch(`${API}/trees/`).then(r=>r.json()),
        authFetch(`${API}/tree-categories/`).then(r=>r.json())
      ]);
      allUsers=users; allZones=zones; allTrees=trees; allCategories=cats;
      animCount(document.getElementById("userCount"), users.length);
      animCount(document.getElementById("zoneCount"), zones.length);
      animCount(document.getElementById("treeCount"), trees.length);
      renderCategories();
      renderZones();
    } catch(e){ console.error("Dashboard Error:", e); }
  }

  /* ── CATEGORIES ── */
  function renderCategories() {
    const box = document.getElementById("categoryBox");
    document.getElementById("catChip").textContent = allCategories.length + " types";
    if (!allCategories.length) { box.innerHTML=`<div class="empty-state">No categories yet. Click "+ Add Category" to create one.</div>`; return; }

    const grid = document.createElement("div");
    grid.className = "cat-grid";

    allCategories.forEach(cat => {
      const count = allTrees.filter(t=>t.category==cat.id).length;
      const card = document.createElement("div");
      card.className = "cat-card";
      card.innerHTML = `
        <button class="cat-del" title="Delete" onclick="event.stopPropagation();askDeleteCategory(${cat.id},'${cat.name.replace(/'/g,"\\'")}')">✕</button>
        <div class="cat-img-wrap">
          ${cat.icon
            ? `<img src="${cat.icon}" alt="${cat.name}" onerror="this.parentNode.innerHTML='<span class=cat-fallback>🌱</span>'">`
            : `<span class="cat-fallback">🌱</span>`}
        </div>
        <div class="cat-name">${cat.name}</div>
        <span class="cat-count">${count} tree${count!==1?'s':''}</span>`;
      grid.appendChild(card);
    });
    box.innerHTML = "";
    box.appendChild(grid);
  }

  /* ── ZONES ── */
  function renderZones() {
    const box = document.getElementById("zoneBox");
    document.getElementById("zoneChip").textContent = allZones.length + " zones";
    if (!allZones.length) { box.innerHTML=`<div class="empty-state">No zones found.</div>`; return; }

    box.innerHTML = "";
    const grouped = {};
    allZones.forEach(z=>{ const k=z.plantation_name||z.plantation||"Unknown"; (grouped[k]=grouped[k]||[]).push(z); });

    const frag = document.createDocumentFragment();

    Object.keys(grouped).forEach(plantation => {
      const sec = document.createElement("div");
      sec.className = "plant-section";
      sec.innerHTML = `<div class="plant-label">🌱 ${plantation}</div>`;

      grouped[plantation].forEach(zone=>{
        const workers = allUsers.filter(u=>{
          const isWorker = u.role && u.role.toLowerCase()!=="admin";
          const inZone   = u.zone===zone.name;
          const inPlant  = u.plantation===plantation;
          return isWorker&&inZone&&inPlant;
        });

        const row = document.createElement("div");
        row.className = "zone-row";
        row.innerHTML = `
          <span class="zone-name">📌 Zone ${zone.name}</span>
          <div style="display:flex;align-items:center;gap:10px;">
            <span class="zone-badge">${workers.length} worker${workers.length!==1?'s':''}</span>
            <span class="zone-chevron">▼</span>
          </div>`;

        const wp = document.createElement("div");
        wp.className = "worker-panel";

        if (!workers.length) {
          wp.innerHTML = `<div class="no-workers">No workers assigned to this zone.</div>`;
        } else {
          wp.innerHTML = workers.map(w=>{
            const init = (w.username||"?").charAt(0).toUpperCase();
            const organ = (w.organ&&w.organ!=='-')?w.organ:"";
            return `<div class="worker-row">
              <div class="w-avatar">${init}</div>
              <div style="flex:1;min-width:0;">
                <div class="w-name">${w.username}</div>
                <div class="w-role">${w.role||"Worker"}</div>
              </div>
              ${organ?`<span class="w-organ">${organ}</span>`:''}
            </div>`;
          }).join("");
        }

        row.onclick = ()=>{
          const open = wp.classList.toggle("open");
          row.querySelector(".zone-chevron").style.transform = open ? "rotate(180deg)" : "";
        };

        sec.appendChild(row);
        sec.appendChild(wp);
      });

      frag.appendChild(sec);
    });

    box.appendChild(frag);
  }

  /* ── USER INFO ── */
  function loadUserInfo() {
    const name = localStorage.getItem("username") || "Admin";
    const role = localStorage.getItem("role") || "admin";
    const zone = localStorage.getItem("zone_name") || "—";
    document.getElementById("userName").textContent = name;
    document.getElementById("userRole").textContent = role==="admin" ? "super_admin" : "worker · "+zone;
  }

  loadDashboard();
  loadUserInfo();
</script>
</body>
</html>