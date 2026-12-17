/**
 * FLORMATCH • TINDER DE RAMOS FLORALES
 * Diseño ultra-minimalista enfocado 100% en las fotos de ramos reales.
 * Mínimo texto sobre la foto, sin nombres científicos, sin porcentajes de match.
 * Desliza arriba o toca para desplegar la descripción completa.
 */

// ============================================================================
// 1. CATÁLOGO EXCLUSIVO DE RAMOS FLORALES REALES (BOUQUETS)
// ============================================================================
const REAL_BOUQUETS_CATALOG = [
  {
    id: 'ramo-pasion-carmesi',
    name: 'Ramo Pasión Carmesí',
    image: 'https://images.unsplash.com/photo-1561181286-d3fee7d55364?auto=format&fit=crop&w=900&q=80',
    price: 48.00,
    categories: ['romance', 'perfume'],
    description: 'Espectacular arreglo de 18 rosas rojas de exportación con follaje fresco de eucalipto dólar. Atado a mano con listón de seda carmesí, ideal para aniversarios y declaraciones de amor.',
    flowersIncluded: 'Rosas Rojas Explorer, Eucalipto cinerea, Hojas de ruscus',
    occasion: 'Romance, Aniversarios, San Valentín',
    careTips: 'Colocar en agua fresca, cortar 1 cm de tallo en diagonal cada 2 días y mantener lejos del sol directo.'
  },
  {
    id: 'ramo-nupcial-pastel',
    name: 'Ramo Romance Pastel',
    image: 'https://images.unsplash.com/photo-1526047932273-341f2a7631f9?auto=format&fit=crop&w=900&q=80',
    price: 58.00,
    categories: ['romance', 'exotic'],
    description: 'Armonía de ensueño con peonías rosas, rosas inglesas color melocotón y flores silvestres en tonos champaña. El ramo favorito para novias y celebraciones elegantes.',
    flowersIncluded: 'Peonías Sarah Bernhardt, Rosas té, Lisianthus crema y flor de cera',
    occasion: 'Bodas, Pedidas de mano, Eventos de gala',
    careTips: 'Rociar pétalos ligeramente y conservar en habitación fresca y ventilada.'
  },
  {
    id: 'ramo-primavera-holandesa',
    name: 'Ramo Tulipanes Vivos',
    image: 'https://images.unsplash.com/photo-1520763185298-1b434c919102?auto=format&fit=crop&w=900&q=80',
    price: 38.00,
    categories: ['romance', 'easy'],
    description: 'Vibrante combinación de tulipanes holandeses en tonos coral, rosa y fuego. Transmite vitalidad, juventud y alegría inmediata en cualquier hogar.',
    flowersIncluded: 'Tulipanes holandeses variados, Follaje verde claro',
    occasion: 'Cumpleaños, Agradecimientos, Alegría primaveral',
    careTips: 'Usar solo 3 a 5 cm de agua bien fría; los tulipanes continúan creciendo hacia la luz.'
  },
  {
    id: 'ramo-girasoles-sol',
    name: 'Ramo Campo Dorado',
    image: 'https://images.unsplash.com/photo-1591886960571-74d43a9d4166?auto=format&fit=crop&w=900&q=80',
    price: 42.00,
    categories: ['easy', 'zen'],
    description: 'Girasoles radiantes de gran porte acompañados de flores de manzanilla silvestre y trigo seco. Un rayo de sol hecho ramo para iluminar el día.',
    flowersIncluded: 'Girasoles gigantes, Matricaria, Follaje silvestre y espigas',
    occasion: 'Graduaciones, Cumpleaños, Deseos de pronta recuperación',
    careTips: 'Requiere abundante agua limpia; cambiar el agua del florero diariamente.'
  },
  {
    id: 'ramo-peonias-exuberante',
    name: 'Ramo Peonías Reales',
    image: 'https://images.unsplash.com/photo-1563245372-f21724e3856d?auto=format&fit=crop&w=900&q=80',
    price: 64.00,
    categories: ['romance', 'perfume', 'exotic'],
    description: 'Lujoso atado de peonías rosadas en floración plena con fragancia dulce embriagadora. Cada flor despliega cientos de delicados pétalos aterciopelados.',
    flowersIncluded: 'Peonías rosadas lactiflora, Brotes verdes ornamentales',
    occasion: 'Amor supremo, Aniversarios de lujo, Detalles inolvidables',
    careTips: 'Evitar corrientes de aire caliente para prolongar la apertura suave de los capullos.'
  },
  {
    id: 'ramo-hortensias-nube',
    name: 'Ramo Hortensias Nube',
    image: 'https://images.unsplash.com/photo-1508610048659-a06b669e3321?auto=format&fit=crop&w=900&q=80',
    price: 52.00,
    categories: ['romance', 'zen'],
    description: 'Pompones voluminosos de hortensias celestes combinadas con mini rosas y follaje verde esmeralda. Transmite una sensación de calma y gratitud profunda.',
    flowersIncluded: 'Hortensias azul cielo, Mini rosas marfil, Hojas de salal',
    occasion: 'Paz, Gratitud sincera, Felicitaciones',
    careTips: 'Las hortensias absorben agua por sus flores; pulverizar los pétalos con agua fresca cada mañana.'
  },
  {
    id: 'ramo-vintage-empolvado',
    name: 'Ramo Rosa Antique',
    image: 'https://images.unsplash.com/photo-1527061011665-3652c757a4d4?auto=format&fit=crop&w=900&q=80',
    price: 46.00,
    categories: ['romance', 'perfume'],
    description: 'Estilo romántico bohemio con rosas en tono rosa empolvado, claveles antiguos y acentos de paniculata. Suave, sutil y sumamente poético.',
    flowersIncluded: 'Rosas inglesas nude, Claveles poéticos, Gypsophila fina',
    occasion: 'Nostalgia romántica, Cumpleaños, Visitas especiales',
    careTips: 'Mantener en agua tibia durante las primeras horas para hidratación profunda.'
  },
  {
    id: 'ramo-fiesta-silvestre',
    name: 'Ramo Silvestre Festivo',
    image: 'https://images.unsplash.com/photo-1519378058457-4c29a0a2efac?auto=format&fit=crop&w=900&q=80',
    price: 44.00,
    categories: ['easy', 'zen'],
    description: 'Ramo desenfadado estilo pradera europea con margaritas, dalias multicolor, verónicas y lavanda. Frescura campestre en su máxima expresión.',
    flowersIncluded: 'Margaritas silvestres, Dalias, Espigas de lavanda y limonium',
    occasion: 'Reuniones familiares, Amistad, Sorpresas espontáneas',
    careTips: 'Retirar las hojas bajas que queden sumergidas en el agua para conservarlo fresco.'
  },
  {
    id: 'ramo-ranunculos-melocoton',
    name: 'Ramo Ranúnculos Seda',
    image: 'https://images.unsplash.com/photo-1567696911980-2eed69a46042?auto=format&fit=crop&w=900&q=80',
    price: 49.00,
    categories: ['romance', 'exotic'],
    description: 'Delicada arquitectura floral con ranúnculos color melocotón pastel envueltos en papel coreano impermeable. Capas infinitas de pétalos ultra sedosos.',
    flowersIncluded: 'Ranúnculos asiáticos melocotón, Eucalipto parvifolia',
    occasion: 'Enamoramiento, Fechas especiales, Felicitaciones',
    careTips: 'Poca agua en florero (unos 4 cm) para no reblandecer los tallos huecos.'
  },
  {
    id: 'ramo-envoltorio-kraft',
    name: 'Ramo Floristería Kraft',
    image: 'https://images.unsplash.com/photo-1572454591674-2739f30d8c40?auto=format&fit=crop&w=900&q=80',
    price: 45.00,
    categories: ['romance', 'easy'],
    description: 'Presentación tradicional de floristería parisina: flores seleccionadas del día cuidadosamente envueltas en papel kraft natural con lazo rústico.',
    flowersIncluded: 'Rosas de jardín, Astilbe rosa, Follaje otoñal',
    occasion: 'Citas románticas, Regalos espontáneos',
    careTips: 'Desatar el lazo antes de colocar en agua para que las flores respiren.'
  },
  {
    id: 'ramo-autor-atelier',
    name: 'Ramo de Autor Atelier',
    image: 'https://images.unsplash.com/photo-1562690868-60bbe7293e94?auto=format&fit=crop&w=900&q=80',
    price: 55.00,
    categories: ['exotic', 'zen'],
    description: 'Diseño exclusivo creado por maestros floristas con texturas contrastantes, flores exóticas y una paleta equilibrada de colores botánicos.',
    flowersIncluded: 'Flores de temporada seleccionadas, Protea mini, Verónicas',
    occasion: 'Regalos corporativos de alta gama, Celebraciones VIP',
    careTips: 'Cortar tallos cada 3 días y añadir una pizca de azúcar al agua.'
  },
  {
    id: 'ramo-claveles-vintage',
    name: 'Ramo Clásicos Poéticos',
    image: 'https://images.unsplash.com/photo-1582794543139-8ac9cb0f7b11?auto=format&fit=crop&w=900&q=80',
    price: 36.00,
    categories: ['easy', 'perfume'],
    description: 'Bouquet ultra duradero de claveles poéticos con aroma especiado a clavo dulce. Permanecen impecables en el florero por más de 15 días.',
    flowersIncluded: 'Claveles antique bicolores, Follaje de lentisco',
    occasion: 'Día de la Madre, Detalles cariñosos duraderos',
    careTips: 'El ramo más resistente; tolera bien ambientes cálidos.'
  },
  {
    id: 'ramo-silvestre-mano',
    name: 'Ramo Silvestre en Mano',
    image: 'https://images.unsplash.com/photo-1494955870715-979ca4f13bf0?auto=format&fit=crop&w=900&q=80',
    price: 39.00,
    categories: ['easy', 'zen'],
    description: 'Atado a mano con tallos a la vista, preparado listo para colocar directamente en jarrón. Belleza natural sin pretensiones.',
    flowersIncluded: 'Flores de pradera, Crisantemos mini, Eucalipto baby blue',
    occasion: 'Decoración del hogar, Alegrar el fin de semana',
    careTips: 'Cambiar el agua cada 2 días para mantener la transparencia cristalina.'
  },
  {
    id: 'ramo-rustico-papel',
    name: 'Ramo Mercado Bohemio',
    image: 'https://images.unsplash.com/photo-1487070183336-b863922373d4?auto=format&fit=crop&w=900&q=80',
    price: 41.00,
    categories: ['romance', 'zen'],
    description: 'Inspirado en los mercados de flores de Ámsterdam, con envoltura protectora artesanal y flores frescas en contrastes cálidos.',
    flowersIncluded: 'Rosas spray, Alstroemerias, Hojas aromáticas',
    occasion: 'Amor cotidiano, Detalles casuales',
    careTips: 'Colocar en agua fresca inmediatamente al llegar a casa.'
  },
  {
    id: 'ramo-botanico-nordico',
    name: 'Ramo Botánico Nórdico',
    image: 'https://images.unsplash.com/photo-1513519245088-0e12902e5a38?auto=format&fit=crop&w=900&q=80',
    price: 47.00,
    categories: ['zen', 'easy'],
    description: 'Equilibrio escandinavo entre flores frescas y elementos botánicos secos de larga duración. Minimalista, moderno y elegante.',
    flowersIncluded: 'Flores preservadas, Algodón natural, Espigas de avena y ruscus',
    occasion: 'Diseño interior, Regalos para amantes del minimalismo',
    careTips: 'Casi no requiere mantenimiento; conservar en sitio seco.'
  },
  {
    id: 'ramo-alta-costura-marfil',
    name: 'Ramo Marfil Imperial',
    image: 'https://images.unsplash.com/photo-1579783900882-c0d3dad7b119?auto=format&fit=crop&w=900&q=80',
    price: 56.00,
    categories: ['exotic', 'zen'],
    description: 'Monocromía majestuosa en blanco puro con lirios orientales, rosas blancas y orquídeas phalaenopsis enmarcadas en verde bosque.',
    flowersIncluded: 'Lirios blancos perfumados, Rosas avalanche, Orquídeas mini',
    occasion: 'Condolencias respetuosas, Bodas elegantes, Deseos de paz',
    careTips: 'Retirar anteras de polen en cuanto los lirios comiencen a abrirse.'
  }
];

// ============================================================================
// 2. ESTADO GLOBAL
// ============================================================================
const AppState = {
  currentCategory: 'all',
  activeDeck: [],
  currentIndex: 0,
  matches: new Map(),
  history: [],
  activeCardEl: null,
  isDetailOpen: false,
  isMenuOpen: false
};

let DOM = {};

function cacheDOMElements() {
  DOM = {
    menuBtn: document.getElementById('menu-btn'),
    menuBadge: document.getElementById('menu-match-badge'),
    menuDrawer: document.getElementById('menu-drawer'),
    drawerBackdrop: document.getElementById('drawer-backdrop'),
    drawerCloseBtn: document.getElementById('drawer-close-btn'),
    
    cardStack: document.getElementById('card-stack'),
    emptyGarden: document.getElementById('empty-garden'),
    emptyMatchCount: document.getElementById('empty-match-count'),
    btnViewMatchesEmpty: document.getElementById('btn-view-matches-empty'),
    btnRestartEmpty: document.getElementById('btn-restart-empty'),
    
    tabBtns: document.querySelectorAll('.drawer-tabs .tab-btn'),
    tabPanels: document.querySelectorAll('.drawer-content .tab-panel'),
    tabMatchesCount: document.getElementById('tab-matches-count'),
    
    matchesList: document.getElementById('matches-list'),
    matchesEmpty: document.getElementById('matches-empty'),
    bouquetSummary: document.getElementById('bouquet-summary'),
    summaryStems: document.getElementById('summary-stems'),
    summaryPrice: document.getElementById('summary-price'),
    btnCheckout: document.getElementById('btn-checkout'),
    
    categoryChips: document.getElementById('category-chips'),
    btnRewind: document.getElementById('btn-rewind'),
    btnRestart: document.getElementById('btn-restart'),
    
    detailSheet: document.getElementById('detail-sheet'),
    detailBackdrop: document.getElementById('detail-backdrop'),
    sheetCloseBtn: document.getElementById('sheet-close-btn'),
    sheetContent: document.getElementById('sheet-content'),
    
    matchModal: document.getElementById('match-modal'),
    matchModalImg: document.getElementById('match-modal-img'),
    matchModalTitle: document.getElementById('match-modal-title'),
    matchModalDesc: document.getElementById('match-modal-desc'),
    btnContinueSwiping: document.getElementById('btn-continue-swiping'),
    btnOpenMenuFromMatch: document.getElementById('btn-open-menu-from-match'),
    
    checkoutModal: document.getElementById('checkout-modal'),
    checkoutBackdrop: document.getElementById('checkout-backdrop'),
    checkoutCloseBtn: document.getElementById('checkout-close-btn'),
    checkoutItems: document.getElementById('checkout-items'),
    checkoutTotalPrice: document.getElementById('checkout-total-price'),
    btnSendWhatsapp: document.getElementById('btn-send-whatsapp'),
    btnCopyOrder: document.getElementById('btn-copy-order'),
    copyFeedback: document.getElementById('copy-feedback')
  };
}

// ============================================================================
// 3. INICIALIZACIÓN
// ============================================================================
function initApp() {
  cacheDOMElements();
  loadDeck();
  setupEventListeners();
  renderTopCards();
  updateMatchesUI();
}

function loadDeck() {
  let list = REAL_BOUQUETS_CATALOG;
  if (AppState.currentCategory !== 'all') {
    list = REAL_BOUQUETS_CATALOG.filter(b => b.categories.includes(AppState.currentCategory));
  }
  AppState.activeDeck = [...list].sort(() => Math.random() - 0.5);
  AppState.currentIndex = 0;
}

// ============================================================================
// 4. RENDERIZADO DE LAS CARTAS (MÍNIMO TEXTO SOBRE LA FOTO)
// ============================================================================
function renderTopCards() {
  DOM.cardStack.innerHTML = '';
  
  const remaining = AppState.activeDeck.length - AppState.currentIndex;
  
  if (remaining <= 0) {
    DOM.emptyGarden.hidden = false;
    DOM.emptyGarden.classList.add('visible');
    DOM.emptyGarden.style.display = 'flex';
    DOM.emptyMatchCount.textContent = AppState.matches.size;
    return;
  }
  
  DOM.emptyGarden.hidden = true;
  DOM.emptyGarden.classList.remove('visible');
  DOM.emptyGarden.style.display = 'none';
  
  // Precargar imágenes de los siguientes ramos
  for (let k = 0; k < Math.min(4, remaining); k++) {
    const nextB = AppState.activeDeck[AppState.currentIndex + k];
    if (nextB && nextB.image) {
      const preload = new Image();
      preload.src = nextB.image;
    }
  }

  const maxRender = Math.min(3, remaining);
  for (let i = maxRender - 1; i >= 0; i--) {
    const bouquet = AppState.activeDeck[AppState.currentIndex + i];
    const cardEl = createCardElement(bouquet, i);
    DOM.cardStack.appendChild(cardEl);
    
    if (i === 0) {
      AppState.activeCardEl = cardEl;
      attachDragGestures(cardEl, bouquet);
    }
  }
}

function createCardElement(bouquet, depthIndex) {
  const card = document.createElement('div');
  card.className = 'tinder-card';
  card.dataset.index = depthIndex;
  card.dataset.bouquetId = bouquet.id;
  
  // MÍNIMO TEXTO: Solo sellos de swipe, la foto completa del ramo, nombre y precio
  card.innerHTML = `
    <div class="stamp match">MATCH 💖</div>
    <div class="stamp nope">PASAR 🍃</div>

    <!-- Fotografía completa del ramo -->
    <div class="card-media">
      <img src="${bouquet.image}" 
           alt="${bouquet.name}" 
           loading="eager" 
           draggable="false"
           onerror="this.onerror=null; this.src='https://images.unsplash.com/photo-1561181286-d3fee7d55364?auto=format&fit=crop&w=900&q=80';">
    </div>

    <!-- Sombra sutil en la parte inferior para que resalte el nombre -->
    <div class="card-gradient-overlay"></div>

    <!-- Información esencial: Nombre del Ramo, Precio y Guía para ver detalles -->
    <div class="card-info">
      <div class="card-title-row">
        <h2 class="card-common-name">${bouquet.name}</h2>
        <span class="card-price">$${bouquet.price.toFixed(2)}</span>
      </div>
      <div class="card-drag-cue">
        <span>▲ Desliza arriba o toca para ver descripción completa</span>
      </div>
    </div>
  `;
  
  return card;
}

// ============================================================================
// 5. GESTOS: SWIPE IZQUIERDA (PASAR), DERECHA (MATCH), ARRIBA (DESCRIPCIÓN)
// ============================================================================
function attachDragGestures(cardEl, bouquet) {
  let isPointerDown = false;
  let startX = 0;
  let startY = 0;
  let currentX = 0;
  let currentY = 0;
  let hasMoved = false;
  
  const stampMatch = cardEl.querySelector('.stamp.match');
  const stampNope = cardEl.querySelector('.stamp.nope');

  function onPointerDown(e) {
    if (AppState.isDetailOpen || AppState.isMenuOpen) return;
    if (e.button !== undefined && e.button !== 0) return;
    
    isPointerDown = true;
    startX = e.clientX || (e.touches && e.touches[0].clientX);
    startY = e.clientY || (e.touches && e.touches[0].clientY);
    currentX = startX;
    currentY = startY;
    hasMoved = false;
    
    cardEl.style.transition = 'none';
    cardEl.setPointerCapture?.(e.pointerId);
  }

  function onPointerMove(e) {
    if (!isPointerDown) return;
    
    currentX = e.clientX || (e.touches && e.touches[0].clientX);
    currentY = e.clientY || (e.touches && e.touches[0].clientY);
    
    const deltaX = currentX - startX;
    const deltaY = currentY - startY;
    
    if (Math.hypot(deltaX, deltaY) > 8) {
      hasMoved = true;
    }
    
    const rotation = deltaX * 0.08;
    cardEl.style.transform = `translate3d(${deltaX}px, ${deltaY}px, 0) rotate(${rotation}deg)`;
    
    // Indicador visual de match / pasar
    if (deltaX > 20) {
      const progress = Math.min(1, (deltaX - 20) / 90);
      stampMatch.style.opacity = progress;
      stampNope.style.opacity = '0';
    } else if (deltaX < -20) {
      const progress = Math.min(1, Math.abs(deltaX + 20) / 90);
      stampNope.style.opacity = progress;
      stampMatch.style.opacity = '0';
    } else {
      stampMatch.style.opacity = '0';
      stampNope.style.opacity = '0';
    }
  }

  function onPointerUp() {
    if (!isPointerDown) return;
    isPointerDown = false;
    
    const deltaX = currentX - startX;
    const deltaY = currentY - startY;
    
    // Si se arrastra hacia arriba (deltaY negativo significativo): ABRIR DESCRIPCIÓN
    if (deltaY < -55 && Math.abs(deltaX) < 65) {
      resetCardPosition(cardEl, stampMatch, stampNope);
      openBouquetDetail(bouquet);
      return;
    }

    // Si fue solo un tap (toque sin movimiento): ABRIR DESCRIPCIÓN
    if (!hasMoved) {
      resetCardPosition(cardEl, stampMatch, stampNope);
      openBouquetDetail(bouquet);
      return;
    }
    
    const swipeThreshold = 85;
    
    if (deltaX > swipeThreshold) {
      executeSwipe(cardEl, 'match', bouquet);
    } else if (deltaX < -swipeThreshold) {
      executeSwipe(cardEl, 'pass', bouquet);
    } else {
      resetCardPosition(cardEl, stampMatch, stampNope);
    }
  }

  function onPointerCancel() {
    if (isPointerDown) {
      isPointerDown = false;
      resetCardPosition(cardEl, stampMatch, stampNope);
    }
  }

  cardEl.addEventListener('pointerdown', onPointerDown);
  cardEl.addEventListener('pointermove', onPointerMove);
  cardEl.addEventListener('pointerup', onPointerUp);
  cardEl.addEventListener('pointercancel', onPointerCancel);
}

function resetCardPosition(cardEl, stampMatch, stampNope) {
  cardEl.style.transition = 'transform 0.35s cubic-bezier(0.175, 0.885, 0.32, 1.275)';
  cardEl.style.transform = 'translate3d(0, 0, 0) rotate(0deg)';
  if (stampMatch) stampMatch.style.opacity = '0';
  if (stampNope) stampNope.style.opacity = '0';
}

function executeSwipe(cardEl, action, bouquet) {
  const isMatch = action === 'match';
  const throwDistance = isMatch ? 800 : -800;
  const throwRotation = isMatch ? 30 : -30;
  
  cardEl.style.transition = 'transform 0.4s cubic-bezier(0.4, 0, 1, 1), opacity 0.3s ease';
  cardEl.style.transform = `translate3d(${throwDistance}px, 40px, 0) rotate(${throwRotation}deg)`;
  cardEl.style.opacity = '0';
  
  AppState.history.push({ bouquet, action });
  
  if (isMatch) {
    addMatch(bouquet);
    showMatchCelebration(bouquet);
  }
  
  setTimeout(() => {
    AppState.currentIndex++;
    renderTopCards();
  }, 280);
}

// ============================================================================
// 6. GESTIÓN DE MATCHES Y CARRITO
// ============================================================================
function addMatch(bouquet) {
  if (AppState.matches.has(bouquet.id)) {
    const item = AppState.matches.get(bouquet.id);
    item.quantity += 1;
  } else {
    AppState.matches.set(bouquet.id, {
      bouquet: bouquet,
      quantity: 1
    });
  }
  updateMatchesUI();
}

function updateMatchesUI() {
  const totalMatches = AppState.matches.size;
  
  if (totalMatches > 0) {
    DOM.menuBadge.hidden = false;
    DOM.menuBadge.style.display = 'flex';
    DOM.menuBadge.textContent = totalMatches;
  } else {
    DOM.menuBadge.hidden = true;
    DOM.menuBadge.style.display = 'none';
  }
  
  DOM.tabMatchesCount.textContent = totalMatches;
  
  if (totalMatches === 0) {
    DOM.matchesEmpty.style.display = 'block';
    DOM.matchesList.innerHTML = '';
    DOM.bouquetSummary.hidden = true;
    return;
  }
  
  DOM.matchesEmpty.style.display = 'none';
  DOM.bouquetSummary.hidden = false;
  
  let html = '';
  let totalCount = 0;
  let totalPrice = 0;
  
  AppState.matches.forEach((item, id) => {
    const bouquet = item.bouquet;
    const qty = item.quantity;
    const subtotal = bouquet.price * qty;
    totalCount += qty;
    totalPrice += subtotal;
    
    html += `
      <div class="match-item" data-id="${id}">
        <img src="${bouquet.image}" alt="${bouquet.name}" class="match-thumb">
        <div class="match-details">
          <div class="match-name">${bouquet.name}</div>
          <div class="match-price-tag">$${subtotal.toFixed(2)} ($${bouquet.price.toFixed(2)} c/u)</div>
        </div>
        <div class="match-qty-ctrl">
          <button class="qty-btn" onclick="modifyMatchQty('${id}', -1)">−</button>
          <span class="qty-number">${qty}</span>
          <button class="qty-btn" onclick="modifyMatchQty('${id}', 1)">+</button>
          <button class="match-remove-btn" title="Eliminar" onclick="removeMatch('${id}')">✕</button>
        </div>
      </div>
    `;
  });
  
  DOM.matchesList.innerHTML = html;
  DOM.summaryStems.textContent = `${totalCount} ramos`;
  DOM.summaryPrice.textContent = `$${totalPrice.toFixed(2)}`;
}

window.modifyMatchQty = function(id, delta) {
  if (!AppState.matches.has(id)) return;
  const item = AppState.matches.get(id);
  item.quantity += delta;
  if (item.quantity <= 0) {
    AppState.matches.delete(id);
  }
  updateMatchesUI();
};

window.removeMatch = function(id) {
  AppState.matches.delete(id);
  updateMatchesUI();
};

// ============================================================================
// 7. CELEBRACIÓN DE MATCH (SIN PORCENTAJE DE COMPATIBILIDAD)
// ============================================================================
function showMatchCelebration(bouquet) {
  DOM.matchModalImg.src = bouquet.image;
  DOM.matchModalTitle.textContent = bouquet.name;
  DOM.matchModalDesc.textContent = `Añadido a tus favoritos por $${bouquet.price.toFixed(2)}`;
  
  DOM.matchModal.classList.add('open');
}

function closeMatchCelebration() {
  DOM.matchModal.classList.remove('open');
}

// ============================================================================
// 8. DESCRIPCIÓN COMPLETA (BOTTOM SHEET DESLIZADO ARRIBA O TAP)
// ============================================================================
function openBouquetDetail(bouquet) {
  AppState.isDetailOpen = true;
  
  DOM.sheetContent.innerHTML = `
    <div class="sheet-hero">
      <img src="${bouquet.image}" alt="${bouquet.name}">
    </div>

    <div class="sheet-header-title">
      <h2>${bouquet.name}</h2>
      <span class="sheet-price-tag">$${bouquet.price.toFixed(2)}</span>
    </div>

    <div class="sheet-quote">${bouquet.description}</div>

    <h4 class="sheet-section-title">Composición del Ramo</h4>
    <p class="sheet-meaning" style="margin-bottom: 16px;">
      🌸 <strong>Flores:</strong> ${bouquet.flowersIncluded}
    </p>

    <h4 class="sheet-section-title">Ocasión Recomendada</h4>
    <p class="sheet-meaning" style="margin-bottom: 16px;">
      🎁 <strong>Ideal para:</strong> ${bouquet.occasion}
    </p>

    <h4 class="sheet-section-title">Cuidados para Conservarlo Fresco</h4>
    <p class="sheet-meaning" style="margin-bottom: 24px;">
      💧 <strong>Guía del florista:</strong> ${bouquet.careTips}
    </p>

    <div class="sheet-buttons">
      <button class="sheet-btn-pass" id="sheet-btn-pass">🍃 Pasar ramo</button>
      <button class="sheet-btn-match" id="sheet-btn-match">💖 ¡Hacer Match!</button>
    </div>
  `;
  
  document.getElementById('sheet-btn-pass').addEventListener('click', () => {
    closeBouquetDetail();
    if (AppState.activeCardEl) {
      executeSwipe(AppState.activeCardEl, 'pass', bouquet);
    }
  });

  document.getElementById('sheet-btn-match').addEventListener('click', () => {
    closeBouquetDetail();
    if (AppState.activeCardEl) {
      executeSwipe(AppState.activeCardEl, 'match', bouquet);
    }
  });
  
  DOM.detailBackdrop.classList.add('active');
  DOM.detailSheet.classList.add('open');
}

function closeBouquetDetail() {
  AppState.isDetailOpen = false;
  DOM.detailBackdrop.classList.remove('active');
  DOM.detailSheet.classList.remove('open');
}

// ============================================================================
// 9. MENÚ DE 3 LÍNEAS
// ============================================================================
function toggleMenu() {
  if (AppState.isMenuOpen) {
    closeMenu();
  } else {
    openMenu();
  }
}

function openMenu() {
  AppState.isMenuOpen = true;
  DOM.menuBtn.classList.add('open');
  DOM.menuDrawer.classList.add('open');
  DOM.drawerBackdrop.classList.add('active');
  updateMatchesUI();
}

function closeMenu() {
  AppState.isMenuOpen = false;
  DOM.menuBtn.classList.remove('open');
  DOM.menuDrawer.classList.remove('open');
  DOM.drawerBackdrop.classList.remove('active');
}

// ============================================================================
// 10. CHECKOUT Y ENCARGO
// ============================================================================
function openCheckoutModal() {
  if (AppState.matches.size === 0) return;
  
  let html = '';
  let total = 0;
  
  AppState.matches.forEach((item) => {
    const cost = item.bouquet.price * item.quantity;
    total += cost;
    html += `
      <div class="checkout-item">
        <span class="item-title">${item.quantity}x ${item.bouquet.name}</span>
        <span class="item-cost">$${cost.toFixed(2)}</span>
      </div>
    `;
  });
  
  DOM.checkoutItems.innerHTML = html;
  DOM.checkoutTotalPrice.textContent = `$${total.toFixed(2)}`;
  DOM.copyFeedback.hidden = true;
  
  DOM.checkoutBackdrop.classList.add('active');
  DOM.checkoutModal.classList.add('open');
}

function closeCheckoutModal() {
  DOM.checkoutBackdrop.classList.remove('active');
  DOM.checkoutModal.classList.remove('open');
}

function generateOrderSummaryText() {
  let text = `🌸 *PEDIDO FLORMATCH - MI SELECCIÓN DE RAMOS*\n\n`;
  let total = 0;
  
  AppState.matches.forEach((item) => {
    const subtotal = item.bouquet.price * item.quantity;
    total += subtotal;
    text += `• ${item.quantity}x ${item.bouquet.name} - $${subtotal.toFixed(2)}\n`;
  });
  
  text += `\n💰 *Total Estimado:* $${total.toFixed(2)}`;
  text += `\n✨ Preparado por FlorMatch Atelier.`;
  return text;
}

function sendWhatsAppOrder() {
  const text = encodeURIComponent(generateOrderSummaryText());
  const whatsappUrl = `https://wa.me/?text=${text}`;
  window.open(whatsappUrl, '_blank');
}

function copyOrderSummary() {
  const text = generateOrderSummaryText();
  navigator.clipboard.writeText(text).then(() => {
    DOM.copyFeedback.hidden = false;
    setTimeout(() => {
      DOM.copyFeedback.hidden = true;
    }, 2500);
  });
}

// ============================================================================
// 11. EVENT LISTENERS
// ============================================================================
function setupEventListeners() {
  DOM.menuBtn.addEventListener('click', toggleMenu);
  DOM.drawerCloseBtn.addEventListener('click', closeMenu);
  DOM.drawerBackdrop.addEventListener('click', closeMenu);
  
  DOM.tabBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const targetTab = btn.dataset.tab;
      
      DOM.tabBtns.forEach(b => b.classList.remove('active'));
      DOM.tabPanels.forEach(p => p.classList.remove('active'));
      
      btn.classList.add('active');
      const panel = document.getElementById(`tab-${targetTab}`);
      if (panel) panel.classList.add('active');
    });
  });
  
  DOM.categoryChips.addEventListener('click', (e) => {
    const chip = e.target.closest('.chip');
    if (!chip) return;
    
    document.querySelectorAll('.filter-chips .chip').forEach(c => c.classList.remove('active'));
    chip.classList.add('active');
    
    AppState.currentCategory = chip.dataset.category;
    loadDeck();
    renderTopCards();
    closeMenu();
  });
  
  DOM.btnRewind.addEventListener('click', () => {
    if (AppState.history.length === 0) {
      alert('No hay ramos anteriores para rebobinar.');
      return;
    }
    const last = AppState.history.pop();
    if (last.action === 'match') {
      const current = AppState.matches.get(last.bouquet.id);
      if (current) {
        if (current.quantity > 1) current.quantity--;
        else AppState.matches.delete(last.bouquet.id);
      }
      updateMatchesUI();
    }
    if (AppState.currentIndex > 0) {
      AppState.currentIndex--;
      renderTopCards();
    }
    closeMenu();
  });
  
  DOM.btnRestart.addEventListener('click', () => {
    loadDeck();
    renderTopCards();
    closeMenu();
  });
  
  DOM.btnRestartEmpty.addEventListener('click', () => {
    loadDeck();
    renderTopCards();
  });
  
  DOM.btnViewMatchesEmpty.addEventListener('click', () => {
    openMenu();
  });
  
  DOM.btnContinueSwiping.addEventListener('click', closeMatchCelebration);
  DOM.btnOpenMenuFromMatch.addEventListener('click', () => {
    closeMatchCelebration();
    openMenu();
  });
  
  DOM.sheetCloseBtn.addEventListener('click', closeBouquetDetail);
  DOM.detailBackdrop.addEventListener('click', closeBouquetDetail);
  
  DOM.btnCheckout.addEventListener('click', openCheckoutModal);
  DOM.checkoutCloseBtn.addEventListener('click', closeCheckoutModal);
  DOM.checkoutBackdrop.addEventListener('click', closeCheckoutModal);
  DOM.btnSendWhatsapp.addEventListener('click', sendWhatsAppOrder);
  DOM.btnCopyOrder.addEventListener('click', copyOrderSummary);

  window.addEventListener('keydown', (e) => {
    if (AppState.isDetailOpen || AppState.isMenuOpen) {
      if (e.key === 'Escape') {
        closeBouquetDetail();
        closeMenu();
        closeMatchCelebration();
        closeCheckoutModal();
      }
      return;
    }
    
    const remaining = AppState.activeDeck.length - AppState.currentIndex;
    if (remaining <= 0) return;
    
    const bouquet = AppState.activeDeck[AppState.currentIndex];
    
    if (e.key === 'ArrowRight') {
      if (AppState.activeCardEl) executeSwipe(AppState.activeCardEl, 'match', bouquet);
    } else if (e.key === 'ArrowLeft') {
      if (AppState.activeCardEl) executeSwipe(AppState.activeCardEl, 'pass', bouquet);
    } else if (e.key === ' ' || e.key === 'ArrowUp') {
      e.preventDefault();
      openBouquetDetail(bouquet);
    }
  });
}

document.addEventListener('DOMContentLoaded', initApp);
