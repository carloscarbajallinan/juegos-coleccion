/**
 * Atelier Floral - Sistema Sandwich de Ramo Auto-Adaptativo y Proporcional
 * Estructura de alta floristería (Florería Bloom):
 * - Envoltorio auto-adaptativo: ajusta dinámicamente ancho, alto y cuello según las flores colocadas.
 * - wrap-back al fondo, flores al centro, wrap-front adelante cubriendo los tallos.
 * - Tallos largos del doble de longitud.
 * - Editor espacioso de 600px x 800px con scroll vertical.
 * - Zoom centrado sin desfasaje.
 */

const BOTANICAL_CATALOG = {
  primary: [
    {
      id: 'sunflower-bloom',
      name: 'Girasol Bloom',
      type: 'flower',
      width: 114,
      height: 215,
      svg: `
        <svg viewBox="0 0 114 215" width="114" height="215">
          <path d="M 57 85 Q 56 150 57 210" stroke="#3e5735" stroke-width="5.5" fill="none" stroke-linecap="round"/>
          <path d="M 57 140 C 35 130 30 110 42 102 C 52 108 57 125 57 140 Z" fill="#4d6d42"/>
          <g transform="translate(57, 56)">
            ${Array.from({ length: 16 }, (_, i) => {
              const deg = i * 22.5;
              return `<ellipse cx="0" cy="-38" rx="9" ry="26" fill="#f5af19" transform="rotate(${deg})" stroke="#de940a" stroke-width="0.6"/>`;
            }).join('')}
            ${Array.from({ length: 16 }, (_, i) => {
              const deg = i * 22.5 + 11.25;
              return `<ellipse cx="0" cy="-33" rx="8" ry="21" fill="#ffcb2f" transform="rotate(${deg})" stroke="#f0a500" stroke-width="0.5"/>`;
            }).join('')}
            <circle cx="0" cy="0" r="23" fill="#42250d"/>
            <circle cx="0" cy="0" r="19" fill="#5a3312"/>
            <circle cx="0" cy="0" r="15" fill="#381d09"/>
            <circle cx="-5" cy="-5" r="2" fill="#e09e19" opacity="0.7"/>
            <circle cx="6" cy="4" r="2" fill="#e09e19" opacity="0.7"/>
            <circle cx="0" cy="-7" r="1.5" fill="#fcd253" opacity="0.6"/>
            <circle cx="-6" cy="5" r="1.5" fill="#fcd253" opacity="0.6"/>
          </g>
        </svg>
      `
    },
    {
      id: 'rose-red',
      name: 'Rosa Roja Pasión',
      type: 'flower',
      width: 90,
      height: 195,
      svg: `
        <svg viewBox="0 0 90 195" width="90" height="195">
          <path d="M 45 70 Q 46 135 45 190" stroke="#3b5235" stroke-width="4.8" fill="none" stroke-linecap="round"/>
          <path d="M 45 125 C 25 115 22 95 32 88 C 40 94 45 110 45 125 Z" fill="#4a6642"/>
          <path d="M 45 155 Q 56 150 58 142 Q 49 146 45 152" fill="#3b5235"/>
          <g transform="translate(45, 46)">
            <ellipse cx="0" cy="4" rx="38" ry="27" fill="#9e1111" />
            <ellipse cx="-13" cy="-2" rx="27" ry="24" fill="#b81616" />
            <ellipse cx="13" cy="-2" rx="27" ry="24" fill="#b81616" />
            <path d="M -25 0 C -29 -18 0 -26 0 -8 C 0 -26 29 -18 25 0 C 19 19 -19 19 -25 0 Z" fill="#cf1d1d" />
            <path d="M -17 -4 C -19 -17 0 -21 0 -9 C 0 -21 19 -17 17 -4 C 12 12 -12 12 -17 -4 Z" fill="#e02828" />
            <path d="M -9 -8 C -4 -17 4 -17 9 -8 C 7 -2 -7 -2 -9 -8 Z" fill="#9e1111"/>
            <path d="M -5 -8 Q 0 -14 5 -8" stroke="#ff4747" stroke-width="1.8" fill="none"/>
          </g>
        </svg>
      `
    },
    {
      id: 'rose-pink-bloom',
      name: 'Rosa Rosada Dulce',
      type: 'flower',
      width: 90,
      height: 195,
      svg: `
        <svg viewBox="0 0 90 195" width="90" height="195">
          <path d="M 45 70 Q 44 135 45 190" stroke="#435c3c" stroke-width="4.8" fill="none" stroke-linecap="round"/>
          <path d="M 45 130 C 65 120 68 100 58 92 C 50 98 45 115 45 130 Z" fill="#52704a"/>
          <g transform="translate(45, 46)">
            <ellipse cx="0" cy="4" rx="38" ry="27" fill="#d97587" />
            <ellipse cx="-13" cy="-2" rx="27" ry="24" fill="#e8899a" />
            <ellipse cx="13" cy="-2" rx="27" ry="24" fill="#e8899a" />
            <path d="M -25 0 C -29 -18 0 -26 0 -8 C 0 -26 29 -18 25 0 C 19 19 -19 19 -25 0 Z" fill="#f49fb0" />
            <path d="M -17 -4 C -19 -17 0 -21 0 -9 C 0 -21 19 -17 17 -4 C 12 12 -12 12 -17 -4 Z" fill="#fbb6c4" />
            <path d="M -8 -8 C -4 -16 4 -16 8 -8 C 6 -3 -6 -3 -8 -8 Z" fill="#cb6074"/>
            <path d="M -4 -8 Q 0 -13 4 -8" stroke="#ffccd7" stroke-width="1.8" fill="none"/>
          </g>
        </svg>
      `
    },
    {
      id: 'rose-peach',
      name: 'Rosa Melocotón',
      type: 'flower',
      width: 88,
      height: 195,
      svg: `
        <svg viewBox="0 0 88 195" width="88" height="195">
          <path d="M 44 70 Q 44 135 44 190" stroke="#486342" stroke-width="4.8" fill="none" stroke-linecap="round"/>
          <path d="M 44 135 C 24 125 21 105 31 98 C 39 104 44 120 44 135 Z" fill="#587652"/>
          <g transform="translate(44, 46)">
            <ellipse cx="0" cy="4" rx="36" ry="26" fill="#e29b7a" />
            <ellipse cx="-12" cy="-2" rx="26" ry="23" fill="#eda98b" />
            <ellipse cx="12" cy="-2" rx="26" ry="23" fill="#eda98b" />
            <path d="M -23 0 C -27 -18 0 -25 0 -8 C 0 -25 27 -18 23 0 C 17 17 -17 17 -23 0 Z" fill="#f7bba0" />
            <path d="M -16 -4 C -18 -16 0 -20 0 -9 C 0 -20 18 -16 16 -4 C 11 11 -11 11 -16 -4 Z" fill="#ffd1bc" />
            <ellipse cx="0" cy="-8" rx="6" ry="4" fill="#ce7f5b"/>
          </g>
        </svg>
      `
    }
  ],
  complements: [
    {
      id: 'gypsophila-cloud',
      name: 'Paniculata / Gipsófila',
      type: 'foliage',
      width: 100,
      height: 205,
      svg: `
        <svg viewBox="0 0 100 205" width="100" height="205">
          <path d="M 50 85 Q 49 150 50 200" stroke="#688062" stroke-width="3" fill="none"/>
          <path d="M 50 85 Q 26 55 14 38" stroke="#758f6e" stroke-width="1.8" fill="none"/>
          <path d="M 50 85 Q 74 55 86 38" stroke="#758f6e" stroke-width="1.8" fill="none"/>
          <path d="M 50 65 Q 50 40 50 20" stroke="#758f6e" stroke-width="1.8" fill="none"/>
          <circle cx="14" cy="38" r="6" fill="#ffffff" stroke="#dbe5d8" stroke-width="0.8"/>
          <circle cx="86" cy="38" r="6" fill="#ffffff" stroke="#dbe5d8" stroke-width="0.8"/>
          <circle cx="50" cy="20" r="6.5" fill="#ffffff" stroke="#dbe5d8" stroke-width="0.8"/>
          <circle cx="32" cy="36" r="5" fill="#ffffff" stroke="#dbe5d8" stroke-width="0.8"/>
          <circle cx="68" cy="36" r="5" fill="#ffffff" stroke="#dbe5d8" stroke-width="0.8"/>
          <circle cx="22" cy="62" r="5" fill="#ffffff" stroke="#dbe5d8" stroke-width="0.8"/>
          <circle cx="78" cy="62" r="5" fill="#ffffff" stroke="#dbe5d8" stroke-width="0.8"/>
          <circle cx="50" cy="50" r="4.5" fill="#ffffff"/>
        </svg>
      `
    },
    {
      id: 'eucalyptus-bloom',
      name: 'Eucalipto Perimetral',
      type: 'foliage',
      width: 94,
      height: 220,
      svg: `
        <svg viewBox="0 0 94 220" width="94" height="220">
          <path d="M 47 25 Q 45 130 47 215" stroke="#526b52" stroke-width="4" fill="none" stroke-linecap="round"/>
          <ellipse cx="28" cy="48" rx="18" ry="13" fill="#7d967a" transform="rotate(-15 28 48)"/>
          <ellipse cx="66" cy="48" rx="18" ry="13" fill="#8ca589" transform="rotate(15 66 48)"/>
          <ellipse cx="23" cy="90" rx="20" ry="15" fill="#718c6e" transform="rotate(-20 23 90)"/>
          <ellipse cx="71" cy="90" rx="20" ry="15" fill="#7d987a" transform="rotate(20 71 90)"/>
          <ellipse cx="25" cy="135" rx="19" ry="14" fill="#698266" transform="rotate(-18 25 135)"/>
          <ellipse cx="69" cy="135" rx="19" ry="14" fill="#758e72" transform="rotate(18 69 135)"/>
          <circle cx="47" cy="22" r="7.5" fill="#9db49a"/>
        </svg>
      `
    },
    {
      id: 'berries-hypericum',
      name: 'Bayas de Hipericum',
      type: 'foliage',
      width: 68,
      height: 200,
      svg: `
        <svg viewBox="0 0 68 200" width="68" height="200">
          <path d="M 34 60 Q 33 130 34 195" stroke="#4f694a" stroke-width="3.5" fill="none"/>
          <path d="M 34 65 Q 18 45 12 30" stroke="#5d7857" stroke-width="2" fill="none"/>
          <path d="M 34 65 Q 50 45 56 30" stroke="#5d7857" stroke-width="2" fill="none"/>
          <circle cx="12" cy="30" r="7" fill="#c44141"/>
          <circle cx="56" cy="30" r="7" fill="#c44141"/>
          <circle cx="34" cy="20" r="7.5" fill="#db4f4f"/>
          <circle cx="23" cy="42" r="6" fill="#ad3232"/>
          <circle cx="45" cy="42" r="6" fill="#ad3232"/>
          <circle cx="32" cy="18" r="2" fill="#ffffff" opacity="0.6"/>
        </svg>
      `
    }
  ],
  containers: [
    // --- RAMOS AUTO-ADAPTATIVOS (SVGs vectoriales escalables con preserveAspectRatio="none") ---
    {
      id: 'wrap-kraft-bloom',
      name: 'Ramo Kraft Bloom & Lazo Rojo',
      category: 'bouquet',
      svgBack: `
        <svg viewBox="0 0 500 580" preserveAspectRatio="none">
          <defs>
            <linearGradient id="kraft-back-g" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stop-color="#ab875e"/>
              <stop offset="25%" stop-color="#c9a779"/>
              <stop offset="50%" stop-color="#dfc29a"/>
              <stop offset="75%" stop-color="#c9a779"/>
              <stop offset="100%" stop-color="#9e794f"/>
            </linearGradient>
          </defs>
          <polygon points="50,90 250,15 450,90 380,570 120,570" fill="url(#kraft-back-g)"/>
          <polygon points="15,135 200,60 220,570 70,570" fill="#947148" opacity="0.45"/>
          <polygon points="485,135 300,60 280,570 430,570" fill="#947148" opacity="0.45"/>
        </svg>
      `,
      svgFront: `
        <svg viewBox="0 0 420 460" preserveAspectRatio="none">
          <defs>
            <linearGradient id="kraft-f-l" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stop-color="#be9d72"/>
              <stop offset="50%" stop-color="#caa77c"/>
              <stop offset="100%" stop-color="#b69267"/>
            </linearGradient>
            <linearGradient id="kraft-f-r" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stop-color="#d5b88f"/>
              <stop offset="100%" stop-color="#be9869"/>
            </linearGradient>
            <linearGradient id="satin-r" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stop-color="#9e0f0f"/>
              <stop offset="45%" stop-color="#d42020"/>
              <stop offset="100%" stop-color="#800a0a"/>
            </linearGradient>
          </defs>
          <ellipse cx="210" cy="450" rx="95" ry="10" fill="rgba(0,0,0,0.18)"/>
          <polygon points="25,45 210,90 270,450 150,450" fill="url(#kraft-f-l)"/>
          <polygon points="395,45 180,105 150,450 270,450" fill="url(#kraft-f-r)"/>
          <polygon points="55,65 200,115 190,160 40,105" fill="rgba(255,255,255,0.18)"/>
          <g transform="translate(210, 270)">
            <rect x="-60" y="-14" width="120" height="28" rx="6" fill="url(#satin-r)"/>
            <ellipse cx="-30" cy="-9" rx="26" ry="13" fill="#c41a1a" transform="rotate(-30 -30 -9)"/>
            <ellipse cx="30" cy="-9" rx="26" ry="13" fill="#c41a1a" transform="rotate(30 30 -9)"/>
            <circle cx="0" cy="0" r="10" fill="#780808"/>
            <path d="M -8 10 Q -35 50 -42 85 Q -32 90 -22 75 Q -16 48 -4 12 Z" fill="#b01313"/>
            <path d="M 8 10 Q 35 50 42 85 Q 32 90 22 75 Q 16 48 4 12 Z" fill="#b01313"/>
          </g>
        </svg>
      `,
      previewSvg: `
        <svg viewBox="0 0 90 110" width="90" height="110">
          <polygon points="10,25 45,5 80,25 65,105 25,105" fill="#cfb085"/>
          <polygon points="5,30 45,45 60,105 30,105" fill="#be9d72"/>
          <polygon points="85,30 40,50 30,105 60,105" fill="#d5b88f"/>
          <rect x="25" y="65" width="40" height="10" rx="3" fill="#c41a1a"/>
          <circle cx="45" cy="70" r="4" fill="#800a0a"/>
        </svg>
      `
    },
    {
      id: 'wrap-blush-silk',
      name: 'Ramo Seda Rosa & Satén',
      category: 'bouquet',
      svgBack: `
        <svg viewBox="0 0 500 580" preserveAspectRatio="none">
          <defs>
            <linearGradient id="blush-back-g" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stop-color="#d4abab"/>
              <stop offset="50%" stop-color="#f2d2d2"/>
              <stop offset="100%" stop-color="#c99b9b"/>
            </linearGradient>
          </defs>
          <polygon points="50,90 250,15 450,90 380,570 120,570" fill="url(#blush-back-g)"/>
          <polygon points="15,135 200,60 220,570 70,570" fill="#bfa1a1" opacity="0.45"/>
          <polygon points="485,135 300,60 280,570 430,570" fill="#bfa1a1" opacity="0.45"/>
        </svg>
      `,
      svgFront: `
        <svg viewBox="0 0 420 460" preserveAspectRatio="none">
          <defs>
            <linearGradient id="blush-f-l" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stop-color="#e8bfbf"/>
              <stop offset="50%" stop-color="#f5d3d3"/>
              <stop offset="100%" stop-color="#d8aaaa"/>
            </linearGradient>
            <linearGradient id="blush-ribbon-g" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stop-color="#a3364f"/>
              <stop offset="50%" stop-color="#c94966"/>
              <stop offset="100%" stop-color="#7a2438"/>
            </linearGradient>
          </defs>
          <ellipse cx="210" cy="450" rx="95" ry="10" fill="rgba(0,0,0,0.14)"/>
          <polygon points="25,45 210,90 270,450 150,450" fill="url(#blush-f-l)"/>
          <polygon points="395,45 180,105 150,450 270,450" fill="#ecd0d0"/>
          <g transform="translate(210, 270)">
            <rect x="-60" y="-14" width="120" height="28" rx="6" fill="url(#blush-ribbon-g)"/>
            <ellipse cx="-30" cy="-9" rx="26" ry="13" fill="#c94966" transform="rotate(-30 -30 -9)"/>
            <ellipse cx="30" cy="-9" rx="26" ry="13" fill="#c94966" transform="rotate(30 30 -9)"/>
            <circle cx="0" cy="0" r="10" fill="#7a2438"/>
            <path d="M -8 10 Q -35 50 -42 85 Q -32 90 -22 75 Q -16 48 -4 12 Z" fill="#a3364f"/>
            <path d="M 8 10 Q 35 50 42 85 Q 32 90 22 75 Q 16 48 4 12 Z" fill="#a3364f"/>
          </g>
        </svg>
      `,
      previewSvg: `
        <svg viewBox="0 0 90 110" width="90" height="110">
          <polygon points="10,25 45,5 80,25 65,105 25,105" fill="#f2d2d2"/>
          <polygon points="5,30 45,45 60,105 30,105" fill="#e8bfbf"/>
          <polygon points="85,30 40,50 30,105 60,105" fill="#fce4e4"/>
          <rect x="25" y="65" width="40" height="10" rx="3" fill="#c94966"/>
        </svg>
      `
    },
    {
      id: 'wrap-noir-gold',
      name: 'Ramo Noir & Lazo Oro',
      category: 'bouquet',
      svgBack: `
        <svg viewBox="0 0 500 580" preserveAspectRatio="none">
          <polygon points="50,90 250,15 450,90 380,570 120,570" fill="#242624"/>
          <polygon points="15,135 200,60 220,570 70,570" fill="#181918" opacity="0.6"/>
          <polygon points="485,135 300,60 280,570 430,570" fill="#181918" opacity="0.6"/>
        </svg>
      `,
      svgFront: `
        <svg viewBox="0 0 420 460" preserveAspectRatio="none">
          <defs>
            <linearGradient id="gold-r-g" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stop-color="#c99f3b"/>
              <stop offset="50%" stop-color="#ebd17d"/>
              <stop offset="100%" stop-color="#a47d24"/>
            </linearGradient>
          </defs>
          <ellipse cx="210" cy="450" rx="95" ry="10" fill="rgba(0,0,0,0.2)"/>
          <polygon points="25,45 210,90 270,450 150,450" fill="#2d2f2d"/>
          <polygon points="395,45 180,105 150,450 270,450" fill="#393b39"/>
          <g transform="translate(210, 270)">
            <rect x="-60" y="-14" width="120" height="28" rx="6" fill="url(#gold-r-g)"/>
            <ellipse cx="-30" cy="-9" rx="26" ry="13" fill="#ebd17d" transform="rotate(-30 -30 -9)"/>
            <ellipse cx="30" cy="-9" rx="26" ry="13" fill="#ebd17d" transform="rotate(30 30 -9)"/>
            <circle cx="0" cy="0" r="10" fill="#a47d24"/>
            <path d="M -8 10 Q -35 50 -42 85 Q -32 90 -22 75 Q -16 48 -4 12 Z" fill="#c99f3b"/>
            <path d="M 8 10 Q 35 50 42 85 Q 32 90 22 75 Q 16 48 4 12 Z" fill="#c99f3b"/>
          </g>
        </svg>
      `,
      previewSvg: `
        <svg viewBox="0 0 90 110" width="90" height="110">
          <polygon points="10,25 45,5 80,25 65,105 25,105" fill="#242624"/>
          <polygon points="5,30 45,45 60,105 30,105" fill="#2d2f2d"/>
          <polygon points="85,30 40,50 30,105 60,105" fill="#393b39"/>
          <rect x="25" y="65" width="40" height="10" rx="3" fill="#ebd17d"/>
        </svg>
      `
    },
    {
      id: 'vase-bloom-ceramic',
      name: 'Florero Cerámica Arena',
      category: 'vase',
      svgBack: `
        <svg viewBox="0 0 450 500" preserveAspectRatio="none">
          <ellipse cx="225" cy="80" rx="68" ry="18" fill="#3a3225"/>
        </svg>
      `,
      svgFront: `
        <svg viewBox="0 0 450 500" preserveAspectRatio="none">
          <defs>
            <linearGradient id="ceramic-b-g" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stop-color="#cfc4b0"/>
              <stop offset="35%" stop-color="#ded5c3"/>
              <stop offset="70%" stop-color="#eee6d5"/>
              <stop offset="100%" stop-color="#c5b9a4"/>
            </linearGradient>
          </defs>
          <ellipse cx="225" cy="485" rx="95" ry="12" fill="rgba(0,0,0,0.12)"/>
          <path d="M 157 80 Q 225 88 293 80 L 308 165 Q 348 275 320 425 Q 310 480 225 480 Q 140 480 130 425 Q 102 275 142 165 Z" fill="url(#ceramic-b-g)"/>
          <path d="M 157 80 Q 225 88 293 80 Q 225 96 157 80 Z" fill="#c5b9a4" stroke="#ded5c3" stroke-width="2"/>
        </svg>
      `,
      previewSvg: `
        <svg viewBox="0 0 90 110" width="90" height="110">
          <ellipse cx="45" cy="25" rx="18" ry="5" fill="#3a3225"/>
          <path d="M 27 25 L 30 45 Q 20 70 25 100 L 65 100 Q 70 70 60 45 L 63 25 Z" fill="#ded5c3"/>
        </svg>
      `
    },
    {
      id: 'wrap-none',
      name: 'Sin Envoltura (Tallo Libre)',
      category: 'none',
      svgBack: `
        <svg viewBox="0 0 450 500" preserveAspectRatio="none"></svg>
      `,
      svgFront: `
        <svg viewBox="0 0 450 500" preserveAspectRatio="none">
          <ellipse cx="225" cy="450" rx="65" ry="8" fill="rgba(0,0,0,0.08)"/>
          <g transform="translate(225, 385)">
            <rect x="-45" y="-8" width="90" height="16" rx="4" fill="#bfa580"/>
            <ellipse cx="-20" cy="-6" rx="11" ry="5.5" fill="#a68c68" transform="rotate(-15 -20 -6)"/>
            <ellipse cx="20" cy="-6" rx="11" ry="5.5" fill="#a68c68" transform="rotate(15 20 -6)"/>
            <circle cx="0" cy="0" r="7" fill="#8f7451"/>
          </g>
        </svg>
      `,
      previewSvg: `
        <svg viewBox="0 0 90 110" width="90" height="110">
          <ellipse cx="45" cy="95" rx="20" ry="4" fill="rgba(0,0,0,0.08)"/>
          <rect x="30" y="75" width="30" height="8" rx="2" fill="#bfa580"/>
        </svg>
      `
    }
  ]
};

class FlowerAtelier {
  constructor() {
    this.stems = [];
    this.currentContainerId = 'wrap-kraft-bloom';
    this.currentFilter = 'bouquet';
    this.selectedStemId = null;
    this.isWrapped = false;
    this.isZoomMode = true;

    // Elementos DOM
    this.stage = document.getElementById('canvas-stage');
    this.bouquetCenter = document.getElementById('bouquet-stage-center');
    this.layerBack = document.getElementById('layer-back');
    this.layerFront = document.getElementById('layer-front');
    this.wrapBack = document.getElementById('wrap-back');
    this.wrapFront = document.getElementById('wrap-front');
    this.emptyHint = document.getElementById('empty-hint');
    this.domeGuide = document.getElementById('dome-guide');
    this.inspector = document.getElementById('item-inspector');
    this.snapshotModal = document.getElementById('snapshot-modal');
    this.btnFinishWrap = document.getElementById('btn-finish-wrap');
    this.btnWrapText = document.getElementById('btn-wrap-text');
    this.phaseStep1 = document.getElementById('phase-step-1');
    this.phaseStep2 = document.getElementById('phase-step-2');
    this.btnZoomToggle = document.getElementById('btn-zoom-toggle');
    this.zoomBtnLabel = document.getElementById('zoom-btn-label');

    this.init();
  }

  init() {
    this.renderContainer(this.currentContainerId);
    this.setWrappedMode(false);
    this.populateCatalog();
    this.bindEvents();
    this.updateCounter();
    this.updateWrapDimensions();

    setTimeout(() => {
      this.stage.scrollTop = 40;
    }, 100);
  }

  /**
   * SISTEMA DE AJUSTE PROPORCIONAL Y AUTO-ADAPTATIVO
   * Calcula el bounding box exacto del conjunto de flores colocado
   * y ajusta el tamaño, cuello y envergadura de las dos capas del ramo.
   */
  updateWrapDimensions() {
    if (!this.wrapBack || !this.wrapFront) return;

    if (this.stems.length === 0) {
      this.wrapBack.style.left = '300px';
      this.wrapBack.style.top = '120px';
      this.wrapBack.style.width = '420px';
      this.wrapBack.style.height = '540px';

      this.wrapFront.style.left = '300px';
      this.wrapFront.style.top = '270px';
      this.wrapFront.style.width = '340px';
      this.wrapFront.style.height = '420px';
      return;
    }

    let minX = Infinity;
    let maxX = -Infinity;
    let minY = Infinity;
    let maxY = -Infinity;
    let totalHeadY = 0;

    this.stems.forEach(stem => {
      const left = stem.x;
      const right = stem.x + (stem.width * stem.scale);
      const top = stem.y;
      const bottom = stem.y + (stem.height * stem.scale);
      const headCenterY = stem.y + (stem.height * stem.scale * 0.38);

      if (left < minX) minX = left;
      if (right > maxX) maxX = right;
      if (top < minY) minY = top;
      if (bottom > maxY) maxY = bottom;
      totalHeadY += headCenterY;
    });

    const flowerSpan = Math.max(160, maxX - minX);
    const centerX = minX + (maxX - minX) / 2;
    const avgHeadY = totalHeadY / this.stems.length;

    // Altura del cuello donde los tallos entran al cono frontal
    const necklineY = Math.max(minY + 70, avgHeadY + 12);
    const totalStemDrop = Math.max(260, (maxY - necklineY) + 75);

    // 1. Capa trasera (wrap-back): se expande en abanico abrazando la copa floral
    const backWidth = Math.max(260, flowerSpan + 90);
    const backHeight = Math.max(380, (maxY - minY) + 110);
    const backTop = Math.max(10, minY - 28);

    this.wrapBack.style.left = `${centerX}px`;
    this.wrapBack.style.top = `${backTop}px`;
    this.wrapBack.style.width = `${backWidth}px`;
    this.wrapBack.style.height = `${backHeight}px`;

    // 2. Capa frontal (wrap-front): se ajusta al cuello del arreglo y cubre los tallos al 100%
    const frontWidth = Math.max(220, flowerSpan + 35);
    this.wrapFront.style.left = `${centerX}px`;
    this.wrapFront.style.top = `${necklineY}px`;
    this.wrapFront.style.width = `${frontWidth}px`;
    this.wrapFront.style.height = `${totalStemDrop}px`;
  }

  setWrappedMode(wrapped) {
    this.isWrapped = wrapped;
    if (wrapped) {
      this.updateWrapDimensions();
      this.wrapBack.classList.remove('wrap-hidden');
      this.wrapBack.classList.add('wrap-visible');
      this.wrapFront.classList.remove('wrap-hidden');
      this.wrapFront.classList.add('wrap-visible');

      this.domeGuide.style.opacity = '0.08';
      this.btnFinishWrap.classList.add('in-wrap-mode');
      this.btnWrapText.textContent = '✏️ Ajustar Flores';
      this.phaseStep1.classList.remove('active');
      this.phaseStep2.classList.add('active');

      this.switchTab('wraps');
    } else {
      this.wrapBack.classList.add('wrap-hidden');
      this.wrapBack.classList.remove('wrap-visible');
      this.wrapFront.classList.add('wrap-hidden');
      this.wrapFront.classList.remove('wrap-visible');

      this.domeGuide.style.opacity = '0.45';
      this.btnFinishWrap.classList.remove('in-wrap-mode');
      this.btnWrapText.textContent = '💐 Envolver Ramo / Florero';
      this.phaseStep1.classList.add('active');
      this.phaseStep2.classList.remove('active');
    }
  }

  renderContainer(containerId) {
    const item = BOTANICAL_CATALOG.containers.find(c => c.id === containerId) || BOTANICAL_CATALOG.containers[0];
    this.currentContainerId = item.id;
    
    this.wrapBack.innerHTML = item.svgBack;
    this.wrapFront.innerHTML = item.svgFront;

    this.updateWrapDimensions();

    document.querySelectorAll('#wraps-cards-container .catalog-item-card').forEach(card => {
      card.classList.toggle('active-vase', card.dataset.id === item.id);
    });
  }

  populateCatalog() {
    const gridPrimary = document.getElementById('palette-primary');
    gridPrimary.innerHTML = '';
    BOTANICAL_CATALOG.primary.forEach(item => {
      gridPrimary.appendChild(this.createCatalogCard(item, 'primary'));
    });

    const gridComplements = document.getElementById('palette-complements');
    gridComplements.innerHTML = '';
    BOTANICAL_CATALOG.complements.forEach(item => {
      gridComplements.appendChild(this.createCatalogCard(item, 'complements'));
    });

    this.renderContainerCards();
  }

  renderContainerCards() {
    const containerEl = document.getElementById('wraps-cards-container');
    if (!containerEl) return;
    containerEl.innerHTML = '';

    const filtered = BOTANICAL_CATALOG.containers.filter(c => {
      if (this.currentFilter === 'all') return true;
      return c.category === this.currentFilter;
    });

    filtered.forEach(item => {
      const card = document.createElement('div');
      card.className = `catalog-item-card ${item.id === this.currentContainerId ? 'active-vase' : ''}`;
      card.dataset.id = item.id;

      const badgeLabel = item.category === 'bouquet' ? 'Ramo' : (item.category === 'vase' ? 'Florero' : 'Libre');

      card.innerHTML = `
        <span class="card-badge">${badgeLabel}</span>
        <div class="card-preview">${item.previewSvg}</div>
        <div class="card-title">${item.name}</div>
      `;
      card.addEventListener('click', () => {
        this.renderContainer(item.id);
        if (!this.isWrapped) {
          this.setWrappedMode(true);
        }
      });
      containerEl.appendChild(card);
    });
  }

  createCatalogCard(item, category) {
    const card = document.createElement('div');
    card.className = 'catalog-item-card';
    card.dataset.id = item.id;
    card.dataset.category = category;
    card.innerHTML = `
      <div class="card-preview">${item.svg}</div>
      <div class="card-title">${item.name}</div>
    `;

    card.addEventListener('click', () => {
      this.addStemToCanvas(item.id, null, null);
    });

    return card;
  }

  switchTab(tabKey) {
    const tabs = document.querySelectorAll('.tab-btn');
    tabs.forEach(t => {
      const isMatch = t.dataset.tab === tabKey;
      t.classList.toggle('active', isMatch);
      t.setAttribute('aria-selected', isMatch ? 'true' : 'false');
    });

    document.querySelectorAll('.palette-grid').forEach(grid => {
      grid.classList.remove('active');
      grid.hidden = true;
    });

    const activeGrid = document.getElementById(`palette-${tabKey}`);
    if (activeGrid) {
      activeGrid.classList.add('active');
      activeGrid.hidden = false;
    }
  }

  bindEvents() {
    const tabs = document.querySelectorAll('.tab-btn');
    tabs.forEach(tab => {
      tab.addEventListener('click', () => {
        this.switchTab(tab.dataset.tab);
      });
    });

    const filterChips = document.querySelectorAll('.filter-chip');
    filterChips.forEach(chip => {
      chip.addEventListener('click', () => {
        filterChips.forEach(c => c.classList.remove('active'));
        chip.classList.add('active');
        this.currentFilter = chip.dataset.filter;
        this.renderContainerCards();
      });
    });

    this.btnFinishWrap.addEventListener('click', () => {
      this.setWrappedMode(!this.isWrapped);
    });

    this.btnZoomToggle.addEventListener('click', () => {
      this.isZoomMode = !this.isZoomMode;
      this.stage.classList.toggle('stage-zoom', this.isZoomMode);
      this.stage.classList.toggle('stage-wide', !this.isZoomMode);
      this.zoomBtnLabel.textContent = this.isZoomMode ? 'Zoom 1.2x' : 'Alejado 0.9x';
    });

    this.stage.addEventListener('pointerdown', (e) => {
      if (e.target === this.stage || e.target.id === 'stage-scroll-canvas' || e.target.classList.contains('canvas-background-glow') || e.target.classList.contains('table-surface') || e.target.id === 'dome-guide') {
        this.deselectAll();
      }
    });

    document.getElementById('btn-clear').addEventListener('click', () => this.clearAll());
    document.getElementById('btn-inspire').addEventListener('click', () => this.generateBloomInspiration());
    document.getElementById('btn-snapshot').addEventListener('click', () => this.captureSnapshot());

    document.getElementById('modal-close-btn').addEventListener('click', () => this.snapshotModal.close());
    document.getElementById('modal-download-btn').addEventListener('click', () => this.downloadSnapshot());

    document.getElementById('inspector-rotate-left').addEventListener('click', () => this.modifySelectedStem({ rotate: -12 }));
    document.getElementById('inspector-rotate-right').addEventListener('click', () => this.modifySelectedStem({ rotate: 12 }));
    document.getElementById('inspector-scale-down').addEventListener('click', () => this.modifySelectedStem({ scale: -0.1 }));
    document.getElementById('inspector-scale-up').addEventListener('click', () => this.modifySelectedStem({ scale: 0.1 }));
    document.getElementById('inspector-layer-toggle').addEventListener('click', () => this.toggleSelectedStemLayer());
    document.getElementById('inspector-delete').addEventListener('click', () => this.deleteSelectedStem());

    window.addEventListener('keydown', (e) => {
      if (!this.selectedStemId) return;

      const step = 8;
      if (e.key === 'ArrowLeft') {
        this.modifySelectedStem({ deltaX: -step });
        e.preventDefault();
      } else if (e.key === 'ArrowRight') {
        this.modifySelectedStem({ deltaX: step });
        e.preventDefault();
      } else if (e.key === 'ArrowUp') {
        this.modifySelectedStem({ deltaY: -step });
        e.preventDefault();
      } else if (e.key === 'ArrowDown') {
        this.modifySelectedStem({ deltaY: step });
        e.preventDefault();
      } else if (e.key === 'Delete' || e.key === 'Backspace') {
        this.deleteSelectedStem();
        e.preventDefault();
      }
    });
  }

  addStemToCanvas(itemId, startX = null, startY = null, initialAngle = null, layer = 'front', customScale = 1) {
    const itemData = [...BOTANICAL_CATALOG.primary, ...BOTANICAL_CATALOG.complements].find(i => i.id === itemId);
    if (!itemData) return;

    const stemId = 'stem_' + Date.now() + '_' + Math.floor(Math.random() * 10000);
    
    const containerWidth = 600;
    const midX = containerWidth / 2;

    const defaultX = midX - (itemData.width / 2) + (Math.random() * 60 - 30);
    const defaultY = 110 + (Math.random() * 50 - 25);
    const angle = initialAngle !== null ? initialAngle : (Math.random() * 24 - 12);

    const stemState = {
      id: stemId,
      itemId: itemData.id,
      x: startX !== null ? startX : defaultX,
      y: startY !== null ? startY : defaultY,
      rotation: angle,
      scale: customScale,
      layer: layer,
      width: itemData.width,
      height: itemData.height
    };

    const el = document.createElement('div');
    el.className = 'placed-stem';
    el.id = stemId;
    el.innerHTML = itemData.svg;
    el.tabIndex = 0;
    el.setAttribute('role', 'button');
    el.setAttribute('aria-label', `${itemData.name}. Usa flechas para mover.`);

    this.applyTransform(el, stemState);

    const targetLayer = stemState.layer === 'front' ? this.layerFront : this.layerBack;
    targetLayer.appendChild(el);

    this.attachDragBehavior(el, stemState);

    this.stems.push(stemState);
    this.selectStem(stemId);
    this.updateCounter();
    this.updateWrapDimensions();

    return stemState;
  }

  attachDragBehavior(el, stemState) {
    let startPointerX = 0;
    let startPointerY = 0;
    let startStemX = 0;
    let startStemY = 0;

    el.addEventListener('pointerdown', (e) => {
      if (e.button !== 0) return;

      this.selectStem(stemState.id);
      
      startPointerX = e.clientX;
      startPointerY = e.clientY;
      startStemX = stemState.x;
      startStemY = stemState.y;

      try {
        el.setPointerCapture(e.pointerId);
      } catch (err) {}

      el.classList.add('dragging');
      e.stopPropagation();
    });

    el.addEventListener('pointermove', (e) => {
      if (!el.hasPointerCapture(e.pointerId)) return;

      const rect = this.bouquetCenter.getBoundingClientRect();
      const currentScale = rect.width / 600;

      const deltaX = (e.clientX - startPointerX) / currentScale;
      const deltaY = (e.clientY - startPointerY) / currentScale;

      const newX = startStemX + deltaX;
      const newY = startStemY + deltaY;

      const clampedX = Math.max(-30, Math.min(newX, 600 - stemState.width + 30));
      const clampedY = Math.max(0, Math.min(newY, 650));

      stemState.x = clampedX;
      stemState.y = clampedY;
      this.applyTransform(el, stemState);
    });

    const stopDrag = () => {
      el.classList.remove('dragging');
      this.updateWrapDimensions();
    };

    el.addEventListener('pointerup', stopDrag);
    el.addEventListener('pointercancel', stopDrag);
    el.addEventListener('lostpointercapture', stopDrag);
  }

  applyTransform(el, state) {
    el.style.left = `${state.x}px`;
    el.style.top = `${state.y}px`;
    el.style.transform = `rotate(${state.rotation}deg) scale(${state.scale})`;
  }

  selectStem(id) {
    this.deselectAll();
    this.selectedStemId = id;
    const el = document.getElementById(id);
    if (el) {
      el.classList.add('selected');
      this.inspector.hidden = false;
    }
  }

  deselectAll() {
    this.selectedStemId = null;
    document.querySelectorAll('.placed-stem').forEach(el => el.classList.remove('selected'));
    this.inspector.hidden = true;
  }

  modifySelectedStem({ rotate = 0, scale = 0, deltaX = 0, deltaY = 0 }) {
    if (!this.selectedStemId) return;
    const stem = this.stems.find(s => s.id === this.selectedStemId);
    const el = document.getElementById(this.selectedStemId);
    if (!stem || !el) return;

    if (rotate) stem.rotation = (stem.rotation + rotate) % 360;
    if (scale) stem.scale = Math.max(0.6, Math.min(1.5, stem.scale + scale));
    if (deltaX) stem.x += deltaX;
    if (deltaY) stem.y += deltaY;

    this.applyTransform(el, stem);
    this.updateWrapDimensions();
  }

  toggleSelectedStemLayer() {
    if (!this.selectedStemId) return;
    const stem = this.stems.find(s => s.id === this.selectedStemId);
    const el = document.getElementById(this.selectedStemId);
    if (!stem || !el) return;

    stem.layer = stem.layer === 'back' ? 'front' : 'back';
    const targetLayer = stem.layer === 'front' ? this.layerFront : this.layerBack;
    targetLayer.appendChild(el);
  }

  deleteSelectedStem() {
    if (!this.selectedStemId) return;
    const index = this.stems.findIndex(s => s.id === this.selectedStemId);
    if (index !== -1) {
      this.stems.splice(index, 1);
    }
    const el = document.getElementById(this.selectedStemId);
    if (el) el.remove();

    this.deselectAll();
    this.updateCounter();
    this.updateWrapDimensions();
  }

  clearAll() {
    this.stems = [];
    this.layerBack.innerHTML = '';
    this.layerFront.innerHTML = '';
    this.deselectAll();
    this.updateCounter();
    this.setWrappedMode(false);
    this.updateWrapDimensions();
  }

  /**
   * Inspiración Estilo Florería Bloom:
   */
  generateBloomInspiration() {
    this.clearAll();
    this.setWrappedMode(false);

    const midX = 300;
    const centerY = 110;

    // 1. Follaje de Eucalipto exterior
    this.addStemToCanvas('eucalyptus-bloom', midX - 165, centerY - 25, -28, 'back', 1.05);
    this.addStemToCanvas('eucalyptus-bloom', midX + 70, centerY - 25, 28, 'back', 1.05);
    this.addStemToCanvas('eucalyptus-bloom', midX - 45, centerY - 60, -4, 'back', 1.1);

    // 2. Nubes de Paniculata/Gipsófila
    this.addStemToCanvas('gypsophila-cloud', midX - 105, centerY - 15, -16, 'back', 0.95);
    this.addStemToCanvas('gypsophila-cloud', midX + 25, centerY - 18, 18, 'back', 0.95);
    this.addStemToCanvas('gypsophila-cloud', midX - 40, centerY + 35, 0, 'front', 0.9);

    // 3. Girasoles Bloom principales
    this.addStemToCanvas('sunflower-bloom', midX - 95, centerY - 25, -10, 'front', 1.12);
    this.addStemToCanvas('sunflower-bloom', midX + 10, centerY - 10, 12, 'front', 1.08);

    // 4. Rosas Rojas Pasión y Rosadas Dulces
    this.addStemToCanvas('rose-red', midX - 40, centerY - 55, 2, 'back', 1.05);
    this.addStemToCanvas('rose-red', midX - 125, centerY + 20, -18, 'front', 1.0);
    this.addStemToCanvas('rose-red', midX + 60, centerY + 40, 16, 'front', 1.02);

    this.addStemToCanvas('rose-pink-bloom', midX - 50, centerY + 45, -6, 'front', 1.0);
    this.addStemToCanvas('rose-pink-bloom', midX + 40, centerY - 45, 14, 'front', 0.98);

    // 5. Bayas de Hipericum
    this.addStemToCanvas('berries-hypericum', midX - 110, centerY - 40, -22, 'back', 0.95);
    this.addStemToCanvas('berries-hypericum', midX + 90, centerY - 5, 24, 'front', 0.95);

    this.deselectAll();
    this.updateWrapDimensions();
  }

  updateCounter() {
    const count = this.stems.length;
    this.emptyHint.style.opacity = count === 0 ? '1' : '0';
  }

  captureSnapshot() {
    const canvas = document.createElement('canvas');
    const ctx = canvas.getContext('2d');
    const dpr = 2;

    canvas.width = 620 * dpr;
    canvas.height = 760 * dpr;
    ctx.scale(dpr, dpr);

    const bgGrad = ctx.createLinearGradient(0, 0, 0, 760);
    bgGrad.addColorStop(0, '#fcfaf6');
    bgGrad.addColorStop(0.72, '#f5efe4');
    bgGrad.addColorStop(1, '#dfd6c8');
    ctx.fillStyle = bgGrad;
    ctx.fillRect(0, 0, 620, 760);

    ctx.fillStyle = '#d3c9b7';
    ctx.fillRect(0, 610, 620, 150);
    ctx.strokeStyle = 'rgba(255, 255, 255, 0.7)';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(0, 610);
    ctx.lineTo(620, 610);
    ctx.stroke();

    const stageClone = this.stage.cloneNode(true);
    stageClone.querySelector('#item-inspector')?.remove();
    stageClone.querySelector('#empty-hint')?.remove();
    stageClone.querySelector('#dome-guide')?.remove();
    stageClone.querySelector('.phase-action-bar')?.remove();

    const cloneBack = stageClone.querySelector('#wrap-back');
    const cloneFront = stageClone.querySelector('#wrap-front');
    if (this.isWrapped) {
      cloneBack?.classList.remove('wrap-hidden');
      cloneBack?.classList.add('wrap-visible');
      cloneFront?.classList.remove('wrap-hidden');
      cloneFront?.classList.add('wrap-visible');
    }

    const svgData = `
      <svg xmlns="http://www.w3.org/2000/svg" width="620" height="760">
        <foreignObject width="100%" height="100%">
          <div xmlns="http://www.w3.org/1999/xhtml" style="width: 100%; height: 100%; position: relative; overflow: hidden;">
            ${stageClone.innerHTML}
          </div>
        </foreignObject>
      </svg>
    `;

    const img = new Image();
    const blob = new Blob([svgData], { type: 'image/svg+xml;charset=utf-8' });
    const url = URL.createObjectURL(blob);

    img.onload = () => {
      ctx.drawImage(img, 0, 0, 620, 760);
      URL.revokeObjectURL(url);

      ctx.fillStyle = '#4f694a';
      ctx.font = 'italic 16px "Cormorant Garamond", Georgia, serif';
      ctx.textAlign = 'center';
      ctx.fillText('Atelier Floral • Arreglo Exclusivo', 310, 735);

      const resultDataUrl = canvas.toDataURL('image/png');
      document.getElementById('snapshot-result-img').src = resultDataUrl;
      this.snapshotModal.showModal();
    };

    img.src = url;
  }

  downloadSnapshot() {
    const img = document.getElementById('snapshot-result-img');
    const a = document.createElement('a');
    a.href = img.src;
    a.download = `ramo-floral-bloom-${Date.now()}.png`;
    a.click();
  }
}

window.addEventListener('DOMContentLoaded', () => {
  window.flowerAtelier = new FlowerAtelier();
});
