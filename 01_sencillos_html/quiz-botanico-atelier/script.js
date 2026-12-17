/**
 * ATELIER BOTANIQUE - QUIZ DE PERSONALIDAD FLORAL
 * High-End Interactive Prototype Logic
 */

document.addEventListener('DOMContentLoaded', () => {

  // ==========================================
  // 1. DATA DEFINITIONS
  // ==========================================

  const COLOR_META = {
    blanco: { name: 'Blanco', label: 'Serenidad & Pureza', hex: '#D6D3CD', barColor: '#D0CDC7' },
    negro: { name: 'Negro', label: 'Misterio & Sofisticación', hex: '#212121', barColor: '#242424' },
    azul: { name: 'Azul', label: 'Calma & Profundidad', hex: '#2B6CB0', barColor: '#2B6CB0' },
    amarillo: { name: 'Amarillo', label: 'Luz Solar & Alegría', hex: '#E5A93C', barColor: '#E5A93C' },
    rojo: { name: 'Rojo', label: 'Pasión & Determinación', hex: '#C53030', barColor: '#C53030' },
    naranja: { name: 'Naranja', label: 'Espíritu Libre & Vitalidad', hex: '#DD6B20', barColor: '#DD6B20' }
  };

  const QUESTIONS = [
    {
      id: 1,
      title: "¿Cuál es tu plan perfecto de fin de semana?",
      options: [
        { letter: "A", text: "Tarde de lectura, café en calma y desconexión en casa ordenada.", color: "blanco" },
        { letter: "B", text: "Noche en un bar clandestino (speakeasy) o plan bohemio a media luz.", color: "negro" },
        { letter: "C", text: "Paseo junto al mar, lago o contemplando un atardecer tranquilo.", color: "azul" },
        { letter: "D", text: "Picnic al aire libre, brunch soleado y risas espontáneas.", color: "amarillo" },
        { letter: "E", text: "Cena elegante, evento exclusivo o cita inolvidable con intensidad.", color: "rojo" },
        { letter: "F", text: "Roadtrip improvisado, explorar una feria de arte o un festival.", color: "naranja" }
      ]
    },
    {
      id: 2,
      title: "Si tus amigos te describieran en una sola palabra, sería:",
      options: [
        { letter: "A", text: "Pacífica y confiable.", color: "blanco" },
        { letter: "B", text: "Enigmática y sofisticada.", color: "negro" },
        { letter: "C", text: "Leal e intuitiva.", color: "azul" },
        { letter: "D", text: "Alegre y chispeante.", color: "amarillo" },
        { letter: "E", text: "Magnética y apasionada.", color: "rojo" },
        { letter: "F", text: "Original y vital.", color: "naranja" }
      ]
    },
    {
      id: 3,
      title: "¿Qué estilo de decoración o ambiente te hace sentir mejor?",
      options: [
        { letter: "A", text: "Estilo nórdico, minimalista, luz natural y espacios despejados.", color: "blanco" },
        { letter: "B", text: "Tonos oscuros, madera rústica, velas, terciopelo y arte con carácter.", color: "negro" },
        { letter: "C", text: "Tonos neutros con detalles marinos, texturas suaves y calma.", color: "azul" },
        { letter: "D", text: "Espacios iluminados por el sol, plantas verdes y detalles cálidos.", color: "amarillo" },
        { letter: "E", text: "Diseños dramáticos, piezas de diseñador y detalles llamativos.", color: "rojo" },
        { letter: "F", text: "Estilo bohemio, ecléctico, lleno de texturas artesanales y color.", color: "naranja" }
      ]
    },
    {
      id: 4,
      title: "Ante un momento de alto estrés, ¿cómo reaccionas naturalmente?",
      options: [
        { letter: "A", text: "Busco silencio absoluto para respirar y ordenar mis ideas.", color: "blanco" },
        { letter: "B", text: "Pongo una coraza protectora, guardo mis cartas y resuelvo a solas.", color: "negro" },
        { letter: "C", text: "Mantengo la cabeza fría, analizo la situación con calma y objetividad.", color: "azul" },
        { letter: "D", text: "Busco el lado positivo o uso el humor para aliviar la tensión.", color: "amarillo" },
        { letter: "E", text: "Tomo el control de inmediato y actúo con determinación decidida.", color: "rojo" },
        { letter: "F", text: "Me muevo, busco desahogo creativo o cambio de ambiente rápidamente.", color: "naranja" }
      ]
    },
    {
      id: 5,
      title: "¿Qué accesorio o prenda nunca falta en tu outfit favorito?",
      options: [
        { letter: "A", text: "Prendas de lino, tonos claros o básicos impecables y limpios.", color: "blanco" },
        { letter: "B", text: "Chaqueta de cuero negro, botas con carácter o abrigo oscuro.", color: "negro" },
        { letter: "C", text: "Joyería delicada de plata/oro blanco o prendas en mezclilla suave.", color: "azul" },
        { letter: "D", text: "Un accesorio llamativo y divertido (lentes de sol o pañuelo alegre).", color: "amarillo" },
        { letter: "E", text: "Labios carmín, blazer entallado o zapatos que impacten.", color: "rojo" },
        { letter: "F", text: "Piezas vintage, estampados tribales o tonos tierra/terracota.", color: "naranja" }
      ]
    },
    {
      id: 6,
      title: "¿Cuál es tu bebida ideal para brindar o consentirte?",
      options: [
        { letter: "A", text: "Infusión de jazmín/manzanilla o copa de vino blanco fresco.", color: "blanco" },
        { letter: "B", text: "Café espresso negro intenso o trago ahumado (whisky/mezcal).", color: "negro" },
        { letter: "C", text: "Agua mineral con rodajas de limón o gin tonic clásico.", color: "azul" },
        { letter: "D", text: "Jugo de cítricos recién exprimido, mimosa o limonada con menta.", color: "amarillo" },
        { letter: "E", text: "Vino tinto con cuerpo o un cóctel seductor como Negroni.", color: "rojo" },
        { letter: "F", text: "Cóctel tropical (Aperol spritz, margarita de maracuyá o sangría fresca).", color: "naranja" }
      ]
    },
    {
      id: 7,
      title: "En tu grupo social, tu rol suele ser:",
      options: [
        { letter: "A", text: "Quien transmite armonía y calma las aguas si hay conflicto.", color: "blanco" },
        { letter: "B", text: "El observador reservado que solo interviene con comentarios agudos.", color: "negro" },
        { letter: "C", text: "El confidente leal al que todos acuden a contarle sus secretos.", color: "azul" },
        { letter: "D", text: "El rayo de sol que contagia sonrisas y anima las reuniones.", color: "amarillo" },
        { letter: "E", text: "El motor que empuja a todos a tomar decisiones audaces.", color: "rojo" },
        { letter: "F", text: "El que siempre propone aventuras fuera de lo convencional.", color: "naranja" }
      ]
    },
    {
      id: 8,
      title: "¿Qué tipo de arte o música te conmueve más?",
      options: [
        { letter: "A", text: "Instrumental clásico, ambient suave o paisajes minimalistas.", color: "blanco" },
        { letter: "B", text: "Indie alternativo, rock oscuro, jazz nocturno o foto en blanco y negro.", color: "negro" },
        { letter: "C", text: "Lo-fi, baladas acústicas profundas o marinas impresionistas.", color: "azul" },
        { letter: "D", text: "Pop optimista, ritmos folk o ilustraciones botánicas alegres.", color: "amarillo" },
        { letter: "E", text: "Flamenco, rock con fuerza, ópera o expresionismo vibrante.", color: "rojo" },
        { letter: "F", text: "Fusión latina, funk contagioso, muralismo urbano o arte psicodélico.", color: "naranja" }
      ]
    },
    {
      id: 9,
      title: "¿Qué buscas transmitir cuando recibes o compras flores?",
      options: [
        { letter: "A", text: "Paz, alivio y orden visual en mi espacio.", color: "blanco" },
        { letter: "B", text: "Distinción, sofisticación fuera de lo común y misterio.", color: "negro" },
        { letter: "C", text: "Serenidad duradera y agradecimiento sincero.", color: "azul" },
        { letter: "D", text: "Alegría inmediata y entusiasmo por vivir.", color: "amarillo" },
        { letter: "E", text: "Afecto apasionado, poder y presencia inolvidable.", color: "rojo" },
        { letter: "F", text: "Calidez hogareña, sorpresa y frescura juguetona.", color: "naranja" }
      ]
    },
    {
      id: 10,
      title: "¿Cuál es tu frase o lema de vida preferido?",
      options: [
        { letter: "A", text: "«Menos es más; la paz mental no es negociable.»", color: "blanco" },
        { letter: "B", text: "«En lo que no todos entienden vive la verdadera belleza.»", color: "negro" },
        { letter: "C", text: "«Fluye con calma; todo llega a su debido tiempo.»", color: "azul" },
        { letter: "D", text: "«Siempre hay una razón para sonreír hoy.»", color: "amarillo" },
        { letter: "E", text: "«Vive con pasión o no vivas a medias.»", color: "rojo" },
        { letter: "F", text: "«La vida es una aventura para quienes se atreven a probar.»", color: "naranja" }
      ]
    }
  ];

  // =========================================================================
  // BOUQUET PROFILES: COMPLETE 36-COMBINATION HAUTE FLORISTERIE MATRIX
  // Covers 100% of Dominant (70%) + Accent (30%) combinations (6x5 Bicolor + 6 Monocromo)
  // =========================================================================
  const BOUQUETS = {
    // -------------------------------------------------------------------------
    // FAMILIA 1: BLANCO DOMINANTE (70% BLANCO)
    // -------------------------------------------------------------------------
    blanco_blanco: {
      name: "Ramo «Pureza Nívea Absoluta»",
      image: "./images/blanco_negro.jpg",
      fallbackKey: "blanco",
      refCode: "REF-BOT-W01",
      tagline: "“La serenidad inmaculada de quien encuentra la mayor elocuencia en el silencio absoluto.”",
      diagnosis: "Tu espíritu busca paz, transparencia y armonía sin ninguna interferencia innecesaria. Eres una persona de mente cristalina, principios nobles y una calma innata que reconforta a quienes te rodean. Tu composición floral es un tributo a la luminosidad total: una selección exclusiva de flores níveas de alta gama que respiran en perfecta sincronía.",
      recipeBase: "70% Rosas blancas de jardín 'Playa Blanca', Lisianthus níveo de doble pétalo y Lilis orientales blancas.",
      recipeAccent: "30% Hortensia blanca nevada, Gypsophila fina 'Million Stars' y peonías marfil.",
      recipeWrap: "Papel de seda blanco perlado con sobrecubierta de papel arroz translúcido y lazo de organza blanca.",
      floristQuote: "La encarnación de la elegancia pura y atemporal, diseñada para purificar cualquier espacio con distinción serena."
    },
    blanco_negro: {
      name: "Ramo «Minimalismo Editorial»",
      image: "./images/blanco_negro.jpg",
      fallbackKey: "blanco",
      refCode: "REF-BOT-W02",
      tagline: "“La sofisticación del silencio, la pureza y la elegancia sin excesos.”",
      diagnosis: "Posees una mente analítica, serena y exquisitamente intuitiva que valora la paz mental sobre cualquier artificio. Tu presencia transmite una calma magnética: prefieres la pulcritud de las líneas arquitectónicas, la luz natural y los contrastes noir sutiles que le otorgan carácter a tu sobriedad.",
      recipeBase: "70% Rosas blancas de jardín 'Playa Blanca', Lisianthus níveo de pétalo doble, Lilis orientales puras y Alstroemerias perla.",
      recipeAccent: "30% Eucalipto preservado en tono carbón noche, bayas oscuras de hipericum y toques de anémona con centro negro.",
      recipeWrap: "Papel kraft de doble faz editorial (negro carbón mate exterior con interior blanco tiza) y lazo de seda cruda marfil.",
      floristQuote: "Una sinfonía de luz y compostura diseñada para proyectar distinción silenciosa con acentos de alta costura."
    },
    blanco_azul: {
      name: "Ramo «Nube Serena & Bruma Marina»",
      image: "./images/azul_blanco.jpg",
      fallbackKey: "blanco",
      refCode: "REF-BOT-W03",
      tagline: "“La quietud del mar en calma y la claridad de los pensamientos transparentes.”",
      diagnosis: "Eres una persona reflexiva, honesta y de una lealtad inquebrantable. Transmites paz y seguridad, siendo el refugio emocional para quienes te rodean. Tu ramo es como una caricia de brisa costera al amanecer: flores níveas acariciadas por destellos celestes y hortensias azul bruma.",
      recipeBase: "70% Rosas blancas iceberg, Tulipanes blancos y Lisianthus perla de tallo largo.",
      recipeAccent: "30% Hortensias celestes, Delphinium azul cielo y cardos Eryngium azul acero.",
      recipeWrap: "Papel translúcido bruma de mar con pliego interior blanco perla y lazo de gasa celeste etéreo.",
      floristQuote: "Un tributo a la calma interior y a la transparencia de los corazones sinceros."
    },
    blanco_amarillo: {
      name: "Ramo «Brisa Solar & Rocío Matinal»",
      image: "./images/amarillo_blanco.jpg",
      fallbackKey: "amarillo",
      refCode: "REF-BOT-W04",
      tagline: "“La calidez sutil de los primeros rayos de sol sobre un campo en flor.”",
      diagnosis: "Posees un optimismo natural que no necesita estridencias para hacerse notar. Tu carácter es dulce, accesible y siempre enfocado en hallar el ángulo positivo. Este ramo une la calma del blanco puro con la frescura luminosa y silvestre de flores amarillas de campo.",
      recipeBase: "70% Rosas blancas 'Mondial', Peonías marfil y Lisianthus blanco cremoso.",
      recipeAccent: "30% Fresias aromáticas amarillas, Craspedia dorada y margaritas matricaria de manzanilla.",
      recipeWrap: "Papel artesanal de fibras de lino natural con cordón de yute fino y lazo amarillo manteca.",
      floristQuote: "Un abrazo de luz suave para comenzar cada día con gratitud y templanza."
    },
    blanco_rojo: {
      name: "Ramo «Romance Níveo & Carmesí»",
      image: "./images/rojo_naranja.jpg",
      fallbackKey: "blanco",
      refCode: "REF-BOT-W05",
      tagline: "“La delicadeza angelical que resguarda una pasión noble y sincera.”",
      diagnosis: "En apariencia proyectas serenidad, templanza y dulzura, pero en tu interior late un corazón apasionado y profundamente entregado a sus ideales y afectos. Tu composición expresa esa dualidad romántica: un manto de pétalos blancos encendido por rosas rojas de terciopelo.",
      recipeBase: "70% Rosas blancas de jardín, Alstroemerias perla y Ranúnculos níveos.",
      recipeAccent: "30% Rosas rojas terciopelo 'Explorer', claveles carmesí y bayas de hipérico rojo rubí.",
      recipeWrap: "Papel blanco mate con filo carmesí de alta costura y cinta de satén rojo escarlata.",
      floristQuote: "El balance perfecto entre compostura exterior y afecto impetuoso."
    },
    blanco_naranja: {
      name: "Ramo «Frescura Cítrica & Lino»",
      image: "./images/naranja_amarillo.jpg",
      fallbackKey: "naranja",
      refCode: "REF-BOT-W06",
      tagline: "“La pureza del orden enriquecida por la frescura de la aventura.”",
      diagnosis: "Te encanta el balance entre la tranquilidad hogareña y las experiencias espontáneas. Eres organizada pero divertida, con un refinado gusto estético. Tu ramo conjuga la arquitectura limpia de las flores blancas con la vitalidad cálida de los tonos melocotón y naranja pastel.",
      recipeBase: "70% Lisianthus blanco, Rosas 'Avalanche' níveas y Hortensias marfil.",
      recipeAccent: "30% Rosas spray tono mandarina suave, Ranúnculos melocotón y eucalipto fresco.",
      recipeWrap: "Papel lino crudo estructurado con sobrecubierta terracota pastel y lazo de cordoncillo fino.",
      floristQuote: "Frescura botánica concebida para espíritus claros que aman innovar con naturalidad."
    },

    // -------------------------------------------------------------------------
    // FAMILIA 2: NEGRO DOMINANTE (70% NEGRO / NOIR)
    // -------------------------------------------------------------------------
    negro_negro: {
      name: "Ramo «Monocromo Noir Imperial»",
      image: "./images/negro_rojo.jpg",
      fallbackKey: "negro",
      refCode: "REF-BOT-B07",
      tagline: "“El encanto absoluto del misterio y la alta distinción fuera de toda norma.”",
      diagnosis: "Tu personalidad es impenetrable, magnética e intensamente elegante. Desprecias lo ordinario y te mueves con seguridad en la exclusividad. Tu ramo es una obra maestra botánica oscura: rosas Black Baccara y flores medianoche que absorben la luz con sofisticación soberbia.",
      recipeBase: "70% Rosas 'Black Baccara' granate noche, Calas negras y Dalias terciopelo medianoche.",
      recipeAccent: "30% Eucalipto preservado negro mate, espigas de mijo oscuro y follaje cotinus púrpura.",
      recipeWrap: "Papel coreano negro azabache impermeable mate con cinta de terciopelo carbón.",
      floristQuote: "Una oda a la singularidad radical y a la autoridad estética de quienes no siguen tendencias."
    },
    negro_blanco: {
      name: "Ramo «Eclipse Haute Couture»",
      image: "./images/blanco_negro.jpg",
      fallbackKey: "negro",
      refCode: "REF-BOT-B08",
      tagline: "“La arquitectura perfecta del contraste eterno entre la sombra y la luz.”",
      diagnosis: "Tienes una visión vanguardista, teatral y precisa del mundo. Tu criterio estético es exigente e implacable. Este ramo es un golpe de efecto: una silueta nocturna estructurada que enmarca destellos níveos resplandecientes como estrellas en medianoche.",
      recipeBase: "70% Dalias borgoña noche, Rosas terciopelo negro y calas oscuras.",
      recipeAccent: "30% Rosas blancas de jardín 'Playa Blanca', Lisianthus níveo y Astilbe blanco puro.",
      recipeWrap: "Papel pliego doble faz noir mate con interior blanco tiza y cinta bicolor blanco y negro.",
      floristQuote: "El contraste absoluto donde cada pétalo cobra máxima intensidad dramática."
    },
    negro_azul: {
      name: "Ramo «Medianoche Zafiro & Abismo»",
      image: "./images/azul_blanco.jpg",
      fallbackKey: "negro",
      refCode: "REF-BOT-B09",
      tagline: "“La profundidad cósmica donde el misterio se funde con la sabiduría silenciosa.”",
      diagnosis: "Eres una persona de intelecto penetrante, gran introspección y un mundo interior inmenso. No revelas tus secretos fácilmente; seleccionas con quién compartir tu brillo. Este ramo evoca la noche sobre el mar: tonos carbón que cobijan la profundidad hipnótica del azul zafiro.",
      recipeBase: "70% Rosas oscuras 'Black Baccara', flores de alcachofa seca y follaje cotinus carbón.",
      recipeAccent: "30% Delphinium azul imperial, Hortensias zafiro profundo y cardos Eryngium azul acero.",
      recipeWrap: "Papel negro medianoche con reflejo tornasol azul noche y cordón de seda azul marino.",
      floristQuote: "Una joya nocturna creada para mentes profundas que aprecian la belleza enigmática."
    },
    negro_amarillo: {
      name: "Ramo «Oro en la Sombra & Alquimia»",
      image: "./images/amarillo_blanco.jpg",
      fallbackKey: "negro",
      refCode: "REF-BOT-B10",
      tagline: "“El destello imprevisto del genio creativo que corta la oscuridad.”",
      diagnosis: "Posees un talento singular para sorprender y reinventarte. Detrás de tu pose reservada habita un ingenio radiante y chispeante. Tu ramo es puro impacto visual: la sobriedad del noir iluminada por acentos florales dorados y solares que rompen cualquier monotonía.",
      recipeBase: "70% Rosas negras terciopelo, Calas carbón y follaje preservado oscuro.",
      recipeAccent: "30% Ranúnculos amarillo oro, Craspedia esférica brillante y orquídeas Oncidium lluvia de oro.",
      recipeWrap: "Papel negro carbón mate con forro dorado metalizado y lazo de satén ocre.",
      floristQuote: "Un destello alquímico que demuestra cómo la luz más bella surge de la sombra."
    },
    negro_rojo: {
      name: "Ramo «Drama & Pasión Nocturna»",
      image: "./images/negro_rojo.jpg",
      fallbackKey: "negro",
      refCode: "REF-BOT-B11",
      tagline: "“El magnetismo seductor de las almas nocturnas y los amores inolvidables.”",
      diagnosis: "Eres un enigma cautivador. Tu personalidad tiene profundidad cinematográfica, determinación indómita y un aprecio visceral por el arte con carácter. No toleras lo superficial; te apasionan las conversaciones que tocan el alma. Tu ramo es una declaración de autoridad estética: pétalos color medianoche que resguardan el fuego ardiente de rosas escarlatas.",
      recipeBase: "70% Rosas 'Black Baccara' de tonalidad granate profundo, Calas negras y Dalias borgoña noche.",
      recipeAccent: "30% Rosas rojas terciopelo 'Explorer', claveles escarlata de tallo largo y follaje de cotinus purpúreo.",
      recipeWrap: "Papel de seda coreano negro medianoche con relieve texturizado mate y cinta de satén borgoña imperial.",
      floristQuote: "Un tributo a la intensidad y al misterio, reservado para quienes no temen adentrarse en su propia grandeza."
    },
    negro_naranja: {
      name: "Ramo «Crepúsculo Ígneo & Carbón»",
      image: "./images/rojo_naranja.jpg",
      fallbackKey: "negro",
      refCode: "REF-BOT-B12",
      tagline: "“Las brasas incandescentes que desafían la oscuridad de la noche.”",
      diagnosis: "Valiente, rebelde y con una energía magnética inusual. Tienes un espíritu transgresor que transforma lo convencional en algo electrizante. Tu ramo combina la densidad del negro con chispas incandescentes de flores anaranjadas y cobrizas.",
      recipeBase: "70% Dalias medianoche, Rosas Black Baccara y ramas de sauce negro.",
      recipeAccent: "30% Rosas inglesas naranja tostado, Aves del paraíso y bayas de hipérico fuego.",
      recipeWrap: "Papel estructurado negro mate con lazo de cuero vegano color cobre viejo.",
      floristQuote: "La fascinación del fuego salvaje que arde libre sobre un lecho de carbón."
    },

    // -------------------------------------------------------------------------
    // FAMILIA 3: AZUL DOMINANTE (70% AZUL / ZAFIRO)
    // -------------------------------------------------------------------------
    azul_azul: {
      name: "Ramo «Profundidad Índigo Monocromática»",
      image: "./images/azul_blanco.jpg",
      fallbackKey: "azul",
      refCode: "REF-BOT-C13",
      tagline: "“La inmensidad infinita del cielo nocturno y la serenidad de la introspección.”",
      diagnosis: "Tienes un alma reflexiva, pacífica y de admirable madurez. No te dejas arrastrar por las modas ni por el ruido exterior. Tu composición monocromática azul es una de las rarezas botánicas más codiciadas, transmitiendo lealtad, paz y devoción absoluta.",
      recipeBase: "70% Hortensias azul zafiro, Delphinium imperial índigo y Agapantos cobalto.",
      recipeAccent: "30% Cardos azules Eryngium, Lisianthus azul celeste y Oxypetalum bruma.",
      recipeWrap: "Papel mate azul noche con ribetes cobalto y lazo de falla azul marino.",
      floristQuote: "Una sinfonía de sosiego oceánico para cultivar la calma y la claridad mental."
    },
    azul_blanco: {
      name: "Ramo «Brisa & Serenidad Costera»",
      image: "./images/azul_blanco.jpg",
      fallbackKey: "azul",
      refCode: "REF-BOT-C14",
      tagline: "“El suspiro del océano y la calma infinita que restaura el espíritu.”",
      diagnosis: "Eres un verdadero remanso de paz en medio del ajetreo cotidiano. Quienes te conocen encuentran en ti un refugio de ecuanimidad, sabiduría y empatía genuina. Esta composición evoca la orilla del mar al amanecer: inflorescencias celestes acariciadas por flores níveas que irradian calma cristalina.",
      recipeBase: "70% Hortensias azul cielo y cobalto suave, Delphinium celestes y Oxypetalum bruma.",
      recipeAccent: "30% Rosas iceberg blancas, Gypsophila fina 'Million Stars', Astilbe níveo y Eucalipto plateado.",
      recipeWrap: "Papel translúcido celofán mate bruma de mar con fondo blanco perla y lazo de gasa celeste etéreo.",
      floristQuote: "Diseñado para brindar sosiego mental y recordar la fluidez infinita con la que abrazas la vida."
    },
    azul_negro: {
      name: "Ramo «Misterio Abisal & Zafiro»",
      image: "./images/negro_rojo.jpg",
      fallbackKey: "azul",
      refCode: "REF-BOT-C15",
      tagline: "“Las aguas profundas donde se guardan los pensamientos más valiosos.”",
      diagnosis: "Posees un temperamento analítico, reservado y de gran entereza moral. Eres fiel a tus convicciones y seleccionas con cuidado a tu círculo más íntimo. Tu ramo traduce esa profundidad con flores azul zafiro enmarcadas en sombras noir.",
      recipeBase: "70% Delphinium azul cobalto, Hortensias zafiro y orquídeas azules importadas.",
      recipeAccent: "30% Calas negras, bayas oscuras de ligustro y follaje cotinus negro carbón.",
      recipeWrap: "Papel azul medianoche con papel interior negro carbón y cinta de raso azul oscuro.",
      floristQuote: "Elegancia nocturna que rinde homenaje a la serenidad inquebrantable."
    },
    azul_amarillo: {
      name: "Ramo «Riviera Soleil & Porcelana»",
      image: "./images/amarillo_blanco.jpg",
      fallbackKey: "azul",
      refCode: "REF-BOT-C16",
      tagline: "“La brisa mediterránea iluminada por el sol radiante de la costa.”",
      diagnosis: "Combinas calma mental con una alegría contagiosa por vivir. Eres equilibrada, culta y con un encanto fresco y veraniego. Este ramo une la serenidad de los azules botánicos con la vivacidad cálida de flores amarillas de campo.",
      recipeBase: "70% Hortensias azul cielo, Delphinium lavanda azulado y Cardos marinos.",
      recipeAccent: "30% Girasoles miniatura, Fresias amarillas y Craspedia dorada.",
      recipeWrap: "Papel de fibra natural tono lino crudo con lazo azul cerúleo.",
      floristQuote: "Un viaje sensorial a la costa donde la luz dorada baña el horizonte azul."
    },
    azul_rojo: {
      name: "Ramo «Majestad Real & Terciopelo»",
      image: "./images/rojo_naranja.jpg",
      fallbackKey: "azul",
      refCode: "REF-BOT-C17",
      tagline: "“La nobleza del espíritu guiada por convicciones firmes e inquebrantables.”",
      diagnosis: "Tu personalidad destila liderazgo natural, orgullo sano y un gran sentido de la justicia. Sabes mantener la compostura pero defiendes con pasión lo que amas. Tu composición es regia: la frialdad distinguida del azul cruzada por el fuego rojo terciopelo.",
      recipeBase: "70% Hortensias azul marino, Delphinium índigo y Cardos azules.",
      recipeAccent: "30% Rosas rojas de tallo largo 'Freedom', Tulipanes rojo sangre y bayas escarlata.",
      recipeWrap: "Papel estructural azul noche con filo dorado y cinta ancha carmesí imperial.",
      floristQuote: "Un diseño regio y poderoso que encarna honor, templanza y pasión decidida."
    },
    azul_naranja: {
      name: "Ramo «Contraste Artístico & Vanguardista»",
      image: "./images/azul_naranja.jpg",
      fallbackKey: "azul_naranja",
      refCode: "REF-BOT-C18",
      tagline: "“La genialidad donde la profundidad mental colisiona con el fuego creativo.”",
      diagnosis: "Posees una dualidad fascinante: una mente reflexiva y serena combinada con una chispa creativa vibrante e indomable. Eres leal y analítica, pero te aburre lo convencional y siempre buscas el ángulo inesperado. Tu ramo encarna esa audacia botánica: serenidad zafiro encendida por el destello radiante de flores ámbar y mandarina.",
      recipeBase: "70% Hortensias azul zafiro, Delphinium imperial índigo, Cardos Eryngium azul acero y Lisianthus azul cielo.",
      recipeAccent: "30% Aves del paraíso miniatura, Rosas inglesas naranja damasco, Ranúnculos mandarina y Alstroemerias coral.",
      recipeWrap: "Pliegos de papel mate azul medianoche con forro interior terracota y lazo en fino hilo de cobre tejido.",
      floristQuote: "Una colisión cromática audaz concebida para espíritus curiosos que inspiran nuevas formas de ver el mundo."
    },

    // -------------------------------------------------------------------------
    // FAMILIA 4: AMARILLO DOMINANTE (70% AMARILLO / SOLAR)
    // -------------------------------------------------------------------------
    amarillo_amarillo: {
      name: "Ramo «Resplandor Solar Puro»",
      image: "./images/amarillo_blanco.jpg",
      fallbackKey: "amarillo",
      refCode: "REF-BOT-Y19",
      tagline: "“La explosión desbordante de alegría, luz y gratitud hacia la vida.”",
      diagnosis: "Eres pura luz, optimismo y generosidad. Tienes la habilidad innata de levantar el ánimo de cualquier persona y convertir un día común en una celebración. Este ramo celebra la energía solar con una opulenta cascada de flores amarillas y doradas de temporada.",
      recipeBase: "70% Girasoles botánicos, Rosas amarillas 'Catalina' y Ranúnculos solares.",
      recipeAccent: "30% Craspedia 'Billy Balls' doradas, Solidago amarillo y Fresias aromáticas doradas.",
      recipeWrap: "Papel artesanal color maíz tostado con cinta de algodón amarillo brillante.",
      floristQuote: "Pura vitamina visual para llenar de sol y vitalidad cualquier rincón."
    },
    amarillo_blanco: {
      name: "Ramo «Luz Solar Silvestre»",
      image: "./images/amarillo_blanco.jpg",
      fallbackKey: "amarillo",
      refCode: "REF-BOT-Y20",
      tagline: "“El brillo inagotable de quien transforma cualquier día común en una fiesta de luz.”",
      diagnosis: "Tu energía es genuinamente solar, cálida y contagiosa. Tienes la virtud incomparable de alegrar los espacios y de conectar con las personas con espontaneidad entrañable. Tu ramo es silvestre de alta gama: flores amarillas resplandecientes que bailan entre destellos blancos campestres.",
      recipeBase: "70% Girasoles miniatura botánicos, Rosas amarillas 'Catalina', Ranúnculos solares y Fresias aromáticas doradas.",
      recipeAccent: "30% Margaritas silvestres de manzanilla botánica, Lisianthus crema y follaje fresco de Ruscus italiano.",
      recipeWrap: "Papel artesanal de fibras naturales color lino crudo con cordel rústico de yute y lazo amarillo mantequilla.",
      floristQuote: "Un soplo de optimismo y vitalidad que celebra la belleza de los comienzos alegres y la gratitud diaria."
    },
    amarillo_negro: {
      name: "Ramo «Oro Contemporáneo & Grafito»",
      image: "./images/blanco_negro.jpg",
      fallbackKey: "amarillo",
      refCode: "REF-BOT-Y21",
      tagline: "“La vanguardia de la alegría que se afirma con audacia y modernismo.”",
      diagnosis: "Eres una persona original, moderna y sumamente segura de tu identidad. Te apasiona el diseño innovador y la estética que rompe convencionalismos. Este ramo contrasta la energía solar de los pétalos amarillos con un marco estructural negro noche.",
      recipeBase: "70% Rosas amarillas de gran porte, Tulipanes dorados y Ranúnculos amarillos.",
      recipeAccent: "30% Eucalipto negro carbón preservado, bayas oscuras y follaje cotinus.",
      recipeWrap: "Papel arquitectónico negro carbón con relieve y cinta geométrica negra y oro.",
      floristQuote: "Un diseño gráfico audaz para personalidades magnéticas y luminosas."
    },
    amarillo_azul: {
      name: "Ramo «Mediterráneo Vivo & Cielos Claros»",
      image: "./images/azul_blanco.jpg",
      fallbackKey: "amarillo",
      refCode: "REF-BOT-Y22",
      tagline: "“La promesa de un verano eterno lleno de optimismo y serenidad.”",
      diagnosis: "Transmites una combinación perfecta de vitalidad y paz mental. Eres optimista pero sabes escuchar con empatía. Tu ramo traduce la luz del sol sobre el mar azul con una composición equilibrada, fresca y aromática.",
      recipeBase: "70% Girasoles, Rosas amarillas y Alstroemerias doradas.",
      recipeAccent: "30% Hortensias celestes, Delphinium azul cielo y lavanda aromática.",
      recipeWrap: "Papel craft azul cielo con interior amarillo pastel y cordón rústico.",
      floristQuote: "La belleza del equilibrio entre entusiasmo radiante y sosiego interior."
    },
    amarillo_rojo: {
      name: "Ramo «Atardecer Festivo & Vitalidad»",
      image: "./images/rojo_naranja.jpg",
      fallbackKey: "amarillo",
      refCode: "REF-BOT-Y23",
      tagline: "“El calor apasionado que celebra cada logro con fiesta y vigor.”",
      diagnosis: "Vives con dinamismo, risas y un entusiasmo contagioso. Eres una persona de acción, sociable y de espíritu festivo. Tu composición estalla en colores cálidos: flores amarillas solares salpicadas de flores rojo pasión.",
      recipeBase: "70% Rosas amarillas 'Catalina', Girasoles y Ranúnculos solares.",
      recipeAccent: "30% Gerberas rojas, Tulipanes rojo fuego y mini rosas spray carmín.",
      recipeWrap: "Papel terracota cálido con forro amarillo azafrán y lazo carmesí.",
      floristQuote: "Un tributo a la pasión por vivir y a la alegría sin límites."
    },
    amarillo_naranja: {
      name: "Ramo «Huerto Dorado de Otoño»",
      image: "./images/naranja_amarillo.jpg",
      fallbackKey: "amarillo",
      refCode: "REF-BOT-Y24",
      tagline: "“La abundancia acogedora de la tierra y los atardeceres miel.”",
      diagnosis: "Eres una persona afectuosa, generosa y de gustos orgánicos. Haces sentir en casa a cualquiera gracias a tu calidez natural. Este ramo recrea un jardín de otoño con matices dorados, miel y ámbar.",
      recipeBase: "70% Rosas amarillas miel, Girasoles campestres y Craspedia dorada.",
      recipeAccent: "30% Rosas naranja melocotón, Alstroemerias coral y espigas de trigo silvestre.",
      recipeWrap: "Papel de fibra natural tono arcilla con lazo de lino tostado.",
      floristQuote: "Un homenaje a la cosecha, la calidez del hogar y la amistad verdadera."
    },

    // -------------------------------------------------------------------------
    // FAMILIA 5: ROJO DOMINANTE (70% ROJO / ESCARLATA)
    // -------------------------------------------------------------------------
    rojo_rojo: {
      name: "Ramo «Pasión Escarlata Imperial»",
      image: "./images/rojo_naranja.jpg",
      fallbackKey: "rojo",
      refCode: "REF-BOT-R25",
      tagline: "“La máxima declaración del amor sublime, incondicional y eterno.”",
      diagnosis: "No conoces la tibieza. En tu corazón laten la devoción, el coraje y la entrega absoluta. Eres magnética, decidida y apasionada. Tu ramo es un clásico inmortal de alta costura: una masa opulenta de rosas rojas de la más alta selección botánica.",
      recipeBase: "70% Rosas rojas terciopelo de tallo largo 'Freedom' y 'Explorer'.",
      recipeAccent: "30% Claveles rojo borgoña, Tulipanes carmín de pétalo doble y follaje de ruscus italiano.",
      recipeWrap: "Papel mate rojo vino con detalles en pan de oro y cinta ancha de satén escarlata.",
      floristQuote: "La cúspide del romanticismo y el poder emocional hecho flor."
    },
    rojo_blanco: {
      name: "Ramo «Elegancia Imperial Carmesí & Perla»",
      image: "./images/rojo_naranja.jpg",
      fallbackKey: "rojo",
      refCode: "REF-BOT-R26",
      tagline: "“El equilibrio perfecto entre el fuego del corazón y la nobleza del alma.”",
      diagnosis: "Posees un carisma arrollador pero con un porte refinado y noble. Sabes liderar con gracia y conmover con sinceridad. Tu ramo entrelaza la potencia de las rosas rojas con la delicadeza pura de flores blancas de porcelana.",
      recipeBase: "70% Rosas rojas aterciopeladas 'Explorer' y Gerberas carmín.",
      recipeAccent: "30% Lisianthus níveo, Lilis orientales blancas y gypsophila nube.",
      recipeWrap: "Papel blanco tiza con interior carmesí profundo y lazo bicolor perla y granate.",
      floristQuote: "La belleza sublime de la pasión templada por la pureza de intención."
    },
    rojo_negro: {
      name: "Ramo «Seducción Gótica & Terciopelo»",
      image: "./images/negro_rojo.jpg",
      fallbackKey: "rojo",
      refCode: "REF-BOT-R27",
      tagline: "“El fuego prohibido que arde en lo más profundo de la noche.”",
      diagnosis: "Misteriosa, apasionada y de una intensidad inolvidable. Te atraen las emociones profundas, el arte con alma y los amores que dejan huella indeleble. Tu ramo encarna esa seducción oscura con rosas rojas sangre enmarcadas en sombras noir.",
      recipeBase: "70% Rosas rojas terciopelo oscuro, Dalias borgoña y tulipanes granate.",
      recipeAccent: "30% Calas negras, bayas de hipérico oscuro y follaje cotinus nocturno.",
      recipeWrap: "Papel negro medianoche con forro rojo sangre y cinta de terciopelo carmesí.",
      floristQuote: "Un magnetismo irresistible para almas audaces que aman sin reservas."
    },
    rojo_azul: {
      name: "Ramo «Fuerza Emocional & Manto Real»",
      image: "./images/rojo_naranja.jpg",
      fallbackKey: "rojo",
      refCode: "REF-BOT-R28",
      tagline: "“El contraste heroico de quien une la valentía con la sabiduría.”",
      diagnosis: "Eres una persona de carácter indomable, protectora y con convicciones sólidas. No te quiebras ante las dificultades. Tu ramo combina la realeza del azul profundo con el vigor inagotable del rojo carmín.",
      recipeBase: "70% Rosas rojas de exportación y flores escarlatas de temporada.",
      recipeAccent: "30% Hortensias azul zafiro, Delphinium cobalto y cardos azules.",
      recipeWrap: "Papel azul índigo de alta gama con ribete dorado y lazo escarlata.",
      floristQuote: "Una composición heroica que proyecta coraje, lealtad y liderazgo."
    },
    rojo_amarillo: {
      name: "Ramo «Fuego Estelar & Resplandor»",
      image: "./images/rojo_naranja.jpg",
      fallbackKey: "rojo",
      refCode: "REF-BOT-R29",
      tagline: "“La chispa ardiente que enciende pasiones y contagia alegría desbordante.”",
      diagnosis: "Vives con intensidad y disfrutas cada momento al máximo. Tu presencia llena de vida cualquier lugar. Tu composición floral es pura energía de fuego y sol: rosas rojas coronadas por destellos dorados y amarillos.",
      recipeBase: "70% Rosas rojas 'Freedom' y Tulipanes carmín brillante.",
      recipeAccent: "30% Fresias aromáticas amarillas, Girasoles miniatura y Craspedia dorada.",
      recipeWrap: "Papel estructurado rojo cereza con forro oro y cinta de organza azafrán.",
      floristQuote: "Una llamarada de alegría y afecto sincero que ilumina cualquier celebración."
    },
    rojo_naranja: {
      name: "Ramo «Llama Viva & Triunfo»",
      image: "./images/rojo_naranja.jpg",
      fallbackKey: "rojo",
      refCode: "REF-BOT-R30",
      tagline: "“La fuerza imparable de quienes viven la vida con fuego, coraje y pasión absoluta.”",
      diagnosis: "No conoces la tibieza. Vives cada emoción con intensidad, liderazgo y un magnetismo que moviliza a los demás. Ante los retos eres decidida, valiente y generosa con tus afectos. Tu composición floral es pura energía viva: una opulenta masa de rosas rojas de terciopelo entrelazada con el pulso cálido de pétalos naranja volcánico y bayas escarlatas.",
      recipeBase: "70% Rosas rojas aterciopeladas de tallo largo 'Freedom', Gerberas carmín y Tulipanes rojo fuego.",
      recipeAccent: "30% Lirios asiáticos anaranjados, Rosas spray 'Babe' tono mandarina encendida y bayas de hipérico rojo rubí.",
      recipeWrap: "Papel estructural carmesí mate con detalles en hoja de oro y listón ancho de falla bermellón.",
      floristQuote: "La máxima expresión de afecto impetuoso y determinación, hecha para celebrar conquistas inolvidables."
    },

    // -------------------------------------------------------------------------
    // FAMILIA 6: NARANJA DOMINANTE (70% NARANJA / TERRACOTA)
    // -------------------------------------------------------------------------
    naranja_naranja: {
      name: "Ramo «Vitalidad Cítrica Pura»",
      image: "./images/naranja_amarillo.jpg",
      fallbackKey: "naranja",
      refCode: "REF-BOT-O31",
      tagline: "“El espíritu indomable que vibra con creatividad, libertad y alegría espontánea.”",
      diagnosis: "Tu personalidad es espontánea, innovadora y vibrante. Amas la libertad, los viajes improvisados y los nuevos proyectos. Tu ramo es una fiesta a la frescura cítrica con flores en toda la gama de naranjas, mandarinas y corales.",
      recipeBase: "70% Rosas naranja de jardín 'Kahala', Tulipanes naranja encendido y Ranúnculos mandarina.",
      recipeAccent: "30% Aves del paraíso miniatura, Alstroemerias coral y flores de caléndula silvestre.",
      recipeWrap: "Papel mate naranja papaya con textura artesanal y cinta de lino terracota.",
      floristQuote: "Inspiración pura y optimismo contagioso para mentes inquietas y audaces."
    },
    naranja_blanco: {
      name: "Ramo «Alba Terracota & Jazmín»",
      image: "./images/naranja_amarillo.jpg",
      fallbackKey: "naranja",
      refCode: "REF-BOT-O32",
      tagline: "“La calidez acogedora de un hogar sereno iluminado por la luz del amanecer.”",
      diagnosis: "Eres una persona cálida, hogareña y de trato sumamente agradable. Sabes crear atmósferas donde todos se sienten cómodos y valorados. Tu ramo combina tonos terracota y melocotón con la pureza relajante de flores blancas aromáticas.",
      recipeBase: "70% Rosas de jardín melocotón, Proteas terracota y Alstroemerias naranja suave.",
      recipeAccent: "30% Lisianthus blanco nieve, Fresias marfil y flores de jazmín silvestre.",
      recipeWrap: "Papel kraft natural con sobrecubierta de lino blanco y lazo de cordoncillo rústico.",
      floristQuote: "La calidez serena de los espacios donde reina el cariño verdadero."
    },
    naranja_negro: {
      name: "Ramo «Ámbar Volcánico & Sombra»",
      image: "./images/negro_rojo.jpg",
      fallbackKey: "naranja",
      refCode: "REF-BOT-O33",
      tagline: "“La audacia electrizante del fuego que ilumina la noche más oscura.”",
      diagnosis: "Tienes un carácter fuerte, auténtico y magnético. No buscas encajar en moldes prestados; te enorgulleces de tu singularidad. Tu ramo contrasta la intensidad del naranja volcánico con envolventes sombras carbón.",
      recipeBase: "70% Aves del paraíso, Rosas naranja quemado y Lirios asiáticos mandarina.",
      recipeAccent: "30% Calas negras, bayas oscuras de ligustro y follaje cotinus purpúreo.",
      recipeWrap: "Papel negro mate azabache con lazo de cuero cobrizo y ribetes de cobre pulido.",
      floristQuote: "Fuerza telúrica y magnetismo para espíritus indomables y genuinos."
    },
    naranja_azul: {
      name: "Ramo «Colisión Audaz Art Déco»",
      image: "./images/azul_naranja.jpg",
      fallbackKey: "azul_naranja",
      refCode: "REF-BOT-O34",
      tagline: "“La magia inesperada donde los opuestos se encuentran para crear belleza sublime.”",
      diagnosis: "Posees un espíritu bohemio, vanguardista y sumamente artístico. Tienes el don de combinar elementos dispares y convertirlos en piezas de conversación admiradas. Tu ramo es una obra maestra de contrastes complementarios.",
      recipeBase: "70% Rosas inglesas naranja damasco, Ranúnculos mandarina y Proteas terracota.",
      recipeAccent: "30% Delphinium azul cielo, Hortensias zafiro y cardos Eryngium azul acero.",
      recipeWrap: "Papel artesanal terracota tostado con forro azul noche y lazo de hilo de cobre.",
      floristQuote: "Audacia de galería para quienes ven el mundo con ojos de diseñador."
    },
    naranja_amarillo: {
      name: "Ramo «Boho Golden Sunset»",
      image: "./images/naranja_amarillo.jpg",
      fallbackKey: "naranja",
      refCode: "REF-BOT-O35",
      tagline: "“La libertad de los atardeceres dorados y la belleza de lo auténticamente libre.”",
      diagnosis: "Tu alma es libre, curiosa y profundamente bohemia. Posees una sensibilidad innata para encontrar la belleza en lo orgánico, lo rústico y lo que cuenta una historia. Te cautivan los viajes espontáneos y la magia nostálgica de la hora dorada. Tu ramo captura la paleta de un cielo al atardecer: tonos terracota, caléndula, ocre y ámbar.",
      recipeBase: "70% Rosas de jardín ámbar 'Kahala', Crisantemos cobrizos, Proteas terracota y Alstroemerias naranja miel.",
      recipeAccent: "30% Varas de oro (Solidago), Craspedia 'Billy Balls' doradas, espigas de trigo silvestre y eucalipto bronce.",
      recipeWrap: "Papel artesanal terracota tostado con sobrecubierta de lino natural y lazo de piel vegana tono coñac.",
      floristQuote: "Un homenaje a la calidez, la originalidad y la poesía que habita en las almas verdaderamente libres."
    },
    naranja_rojo: {
      name: "Ramo «Caléndula & Coral Apasionado»",
      image: "./images/rojo_naranja.jpg",
      fallbackKey: "naranja",
      refCode: "REF-BOT-O36",
      tagline: "“El abrazo cálido y apasionado de quien vive con el corazón en la mano.”",
      diagnosis: "Eres una persona efusiva, sincera y llena de vitalidad. Tu afecto es generoso y leal. No tienes filtros para expresar tu alegría y cariño. Tu composición floral vibra en tonos fuego, coral y caléndula con toques de rosas rojas apasionadas.",
      recipeBase: "70% Rosas spray naranja 'Babe', Dalias mandarina y Gerberas terracota.",
      recipeAccent: "30% Rosas rojas 'Freedom', Tulipanes rojo fuego y bayas de hipérico rubí.",
      recipeWrap: "Papel mate color coral fuego con forro carmesí y cinta de satén bermellón.",
      floristQuote: "Energía solar y pasión desbordante para celebrar vínculos indestructibles."
    }
  };

  // ==========================================
  // 2. STATE VARIABLES
  // ==========================================
  let currentQuestionIndex = 0;
  const userAnswers = new Array(QUESTIONS.length).fill(null);

  // ==========================================
  // 3. DOM ELEMENTS
  // ==========================================
  const welcomeView = document.getElementById('welcome-view');
  const quizView = document.getElementById('quiz-view');
  const loadingView = document.getElementById('loading-view');
  const resultsView = document.getElementById('results-view');

  const btnStart = document.getElementById('btn-start');
  const btnPrev = document.getElementById('btn-prev');
  const btnShare = document.getElementById('btn-share');
  const btnRestart = document.getElementById('btn-restart');
  const btnWhatsapp = document.getElementById('btn-whatsapp');

  const questionCounter = document.getElementById('question-counter');
  const progressPercent = document.getElementById('progress-percent');
  const progressFill = document.getElementById('progress-fill');
  const questionNumberPill = document.getElementById('question-number-pill');
  const questionText = document.getElementById('question-text');
  const optionsGrid = document.getElementById('options-grid');
  const toast = document.getElementById('toast');

  // Results elements
  const bouquetImg = document.getElementById('bouquet-img');
  const bouquetName = document.getElementById('bouquet-name');
  const floralCode = document.getElementById('floral-code');
  const resultTagline = document.getElementById('result-tagline');
  const dominantPill = document.getElementById('dominant-pill');
  const accentPill = document.getElementById('accent-pill');
  const diagnosisText = document.getElementById('diagnosis-text');
  const recipeBase = document.getElementById('recipe-base');
  const recipeAccent = document.getElementById('recipe-accent');
  const recipeWrap = document.getElementById('recipe-wrap');
  const floristQuote = document.getElementById('florist-quote');
  const spectrumBar = document.getElementById('spectrum-bar');
  const spectrumLegend = document.getElementById('spectrum-legend');

  // ==========================================
  // 4. EVENT LISTENERS
  // ==========================================
  btnStart.addEventListener('click', () => {
    switchView(welcomeView, quizView);
    renderQuestion(0);
  });

  btnPrev.addEventListener('click', () => {
    if (currentQuestionIndex > 0) {
      renderQuestion(currentQuestionIndex - 1);
    }
  });

  btnRestart.addEventListener('click', () => {
    resetQuiz();
  });

  btnShare.addEventListener('click', handleShare);

  // ==========================================
  // 5. VIEW CONTROLLER
  // ==========================================
  function switchView(fromView, toView) {
    fromView.classList.remove('active');
    setTimeout(() => {
      toView.classList.add('active');
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }, 150);
  }

  // ==========================================
  // 6. QUESTION RENDERING
  // ==========================================
  function renderQuestion(index) {
    currentQuestionIndex = index;
    const q = QUESTIONS[index];

    // Trigger smooth cinematic fade & translation animation
    if (questionCard) {
      questionCard.classList.remove('card-enter');
      void questionCard.offsetWidth; // Force CSS reflow
      questionCard.classList.add('card-enter');

      // Auto-scroll suave en móviles y pantallas medianas
      if (index > 0) {
        questionCard.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    }

    // Update Counter & Progress
    const stepNumber = index + 1;
    const totalSteps = QUESTIONS.length;
    const percentage = Math.round((stepNumber / totalSteps) * 100);
    const stepFormatted = stepNumber < 10 ? `0${stepNumber}` : stepNumber;
    const totalFormatted = totalSteps < 10 ? `0${totalSteps}` : totalSteps;

    questionCounter.textContent = `Elección ${stepFormatted} / ${totalFormatted}`;
    progressPercent.textContent = `${percentage}%`;
    progressFill.style.width = `${percentage}%`;
    questionNumberPill.textContent = stepFormatted;
    questionText.textContent = q.title;

    // Prev Button State
    btnPrev.disabled = index === 0;

    // Clear and build options
    optionsGrid.innerHTML = '';
    const selectedColor = userAnswers[index];

    q.options.forEach((opt) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'option-btn';
      if (selectedColor === opt.color) {
        btn.classList.add('selected');
      }

      btn.innerHTML = `
        <span class="option-badge">${opt.letter}</span>
        <span class="option-text">${opt.text}</span>
      `;

      btn.addEventListener('click', () => {
        selectOption(opt.color, btn);
      });

      optionsGrid.appendChild(btn);
    });
  }

  function selectOption(color, btnElement) {
    userAnswers[currentQuestionIndex] = color;

    // Visual selection feedback
    const allButtons = optionsGrid.querySelectorAll('.option-btn');
    allButtons.forEach(b => b.classList.remove('selected'));
    btnElement.classList.add('selected');

    // Slight delay for smooth aesthetic transition
    setTimeout(() => {
      if (currentQuestionIndex + 1 < QUESTIONS.length) {
        renderQuestion(currentQuestionIndex + 1);
      } else {
        finishQuiz();
      }
    }, 280);
  }

  // ==========================================
  // 7. FINISH QUIZ & SCORING LOGIC
  // ==========================================
  function finishQuiz() {
    switchView(quizView, loadingView);

    setTimeout(() => {
      calculateAndShowResults();
      switchView(loadingView, resultsView);
    }, 1200);
  }

  function calculateAndShowResults() {
    // Tally colors
    const tally = {
      blanco: 0,
      negro: 0,
      azul: 0,
      amarillo: 0,
      rojo: 0,
      naranja: 0
    };

    userAnswers.forEach(color => {
      if (tally[color] !== undefined) {
        tally[color]++;
      }
    });

    // Rank colors
    const ranked = Object.entries(tally).sort((a, b) => b[1] - a[1]);
    const primary = ranked[0][0];
    // If user has a 2nd color with votes, use it; otherwise, pure monochrome (secondary = primary)
    const secondary = (ranked[1] && ranked[1][1] > 0) ? ranked[1][0] : primary;

    // Direct 36-combination lookup: primary (70%) + secondary (30%)
    const selectedBouquetKey = `${primary}_${secondary}`;
    const bouquet = BOUQUETS[selectedBouquetKey] || BOUQUETS[`${primary}_${primary}`] || BOUQUETS['blanco_blanco'];
    const primaryInfo = COLOR_META[primary];
    const secondaryInfo = COLOR_META[secondary];

    // Fill UI & Robust Image loading
    bouquetImg.alt = bouquet.name;
    bouquetImg.onerror = function() {
      console.warn("No se pudo cargar la imagen relativa:", bouquet.image, "— intentando fallback base64.");
      if (window.BOUQUET_IMAGES_BASE64 && window.BOUQUET_IMAGES_BASE64[bouquet.fallbackKey]) {
        this.onerror = null;
        this.src = window.BOUQUET_IMAGES_BASE64[bouquet.fallbackKey];
      }
    };
    bouquetImg.src = bouquet.image;
    bouquetName.textContent = bouquet.name;
    floralCode.textContent = bouquet.refCode;
    resultTagline.textContent = bouquet.tagline;

    dominantPill.textContent = `70% Dominante: ${primaryInfo.name} (${primaryInfo.label})`;
    accentPill.textContent = `30% Acento: ${secondaryInfo.name} (${secondaryInfo.label})`;

    diagnosisText.textContent = bouquet.diagnosis;
    recipeBase.textContent = bouquet.recipeBase;
    recipeAccent.textContent = bouquet.recipeAccent;
    recipeWrap.textContent = bouquet.recipeWrap;
    floristQuote.textContent = bouquet.floristQuote;

    // Render Spectrum Bar & Legend
    renderSpectrum(tally);

    // Prepare WhatsApp URL
    const waText = `¡Hola Atelier Botanique! 🌿 Acabo de realizar el test de personalidad floral "¿Qué ramo de flores refleja tu esencia?" y mi resultado es el *${bouquet.name}* (${bouquet.refCode}).\n\nDominante: 70% ${primaryInfo.name}\nAcento: 30% ${secondaryInfo.name}\n\nMe encantaría consultar disponibilidad, presentación y cotización para ordenar este arreglo exclusivo. Muchas gracias.`;
    btnWhatsapp.href = `https://wa.me/?text=${encodeURIComponent(waText)}`;
  }

  function renderSpectrum(tally) {
    spectrumBar.innerHTML = '';
    spectrumLegend.innerHTML = '';

    const total = QUESTIONS.length;

    Object.entries(tally).forEach(([colorKey, count]) => {
      if (count > 0) {
        const percent = Math.round((count / total) * 100);
        const meta = COLOR_META[colorKey];

        // Segment in Bar
        const segment = document.createElement('div');
        segment.className = 'spectrum-segment';
        segment.style.width = `${percent}%`;
        segment.style.backgroundColor = meta.barColor;
        segment.title = `${meta.name}: ${percent}% (${count} respuestas)`;
        spectrumBar.appendChild(segment);

        // Chip in Legend
        const chip = document.createElement('div');
        chip.className = 'legend-chip';
        chip.innerHTML = `
          <span class="legend-color" style="background-color: ${meta.barColor};"></span>
          <span>${meta.name} (${percent}%)</span>
        `;
        spectrumLegend.appendChild(chip);
      }
    });
  }

  // ==========================================
  // 8. SHARE & COPY HANDLER
  // ==========================================
  async function handleShare() {
    const shareData = {
      title: 'Quiz Botánico: ¿Qué ramo de flores refleja tu esencia?',
      text: `Descubrí cuál es mi ramo de flores ideal en Atelier Botanique. ¡Haz el test y encuentra el tuyo!`,
      url: window.location.href
    };

    if (navigator.share) {
      try {
        await navigator.share(shareData);
        showToast('¡Compartido con éxito!');
      } catch (err) {
        // Fallback to clipboard if user dismissed or cancelled
        copyToClipboard(window.location.href);
      }
    } else {
      copyToClipboard(window.location.href);
    }
  }

  function copyToClipboard(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text)
        .then(() => showToast('¡Enlace del test copiado al portapapeles! 📋'))
        .catch(() => showToast('Copia la URL desde tu navegador para compartir.'));
    } else {
      showToast('Copia la URL desde tu navegador para compartir.');
    }
  }

  function showToast(message) {
    toast.textContent = message;
    toast.classList.add('show');
    setTimeout(() => {
      toast.classList.remove('show');
    }, 3200);
  }

  // ==========================================
  // 9. RESTART QUIZ
  // ==========================================
  function resetQuiz() {
    userAnswers.fill(null);
    currentQuestionIndex = 0;
    switchView(resultsView, welcomeView);
  }

});
