"""Small launcher translation table with English fallback."""
import locale

from bbport_lang import table as shared_translations
from uncharted_i18n_extra import EXTRA_TRANSLATIONS


LANGUAGES = [
    ('', 'Automatic (Windows)'),
    ('en', 'English'),
    ('es', 'Español'),
    ('pt', 'Português'),
    ('fr', 'Français'),
    ('de', 'Deutsch'),
    ('it', 'Italiano'),
    ('ja', '日本語'),
]


def language_code(value=''):
    if value in {code for code, _name in LANGUAGES if code}:
        return value
    current = locale.getlocale()[0] or 'en'
    code = current.split('_', 1)[0].lower()
    return code if code in TRANSLATIONS else 'en'


TRANSLATIONS = {
    'es': {
        'Keep playing to find out how to earn it.':
        'Sigue jugando para descubrir cómo conseguirlo.',
        'The pictures of buttons in menus and hints. Automatic shows your keys while you use the '
        'keyboard or mouse, Xbox buttons after an Xbox (or other) controller, and the PlayStation '
        'buttons after a PlayStation controller.':
        'Las imágenes de los botones en los menús y las ayudas. Automático muestra tus teclas '
        'mientras usas el teclado o el ratón, los botones de Xbox con un mando de Xbox (u otro), '
        'y los botones de PlayStation con un mando de PlayStation.',
        'Add collection to Steam': 'Añadir la colección a Steam', 'Adjust crop': 'Ajustar recorte',
        'All': 'Todos', 'All files': 'Todos los archivos', 'Aspect ratio': 'Relación de aspecto',
        'Cancel': 'Cancelar', 'Checking vibration support…': 'Comprobando la compatibilidad de vibración…',
        'Connected · Vibration not supported': 'Conectado · Vibración no compatible',
        'Connected · Vibration supported': 'Conectado · Vibración compatible',
        'controller probe failed': 'fallo al probar el control', 'Controller vibration': 'Vibración del control',
        'Could not clear the shader cache: {}': 'No se pudo borrar la caché de sombreadores: {}',
        'Could not detect the controller: {}': 'No se pudo detectar el control: {}',
        'Could not save the input configuration: {}': 'No se pudo guardar la configuración de entrada: {}',
        'Could not stop the game: {}': 'No se pudo detener el juego: {}',
        'Detect controller': 'Detectar el control', 'Detecting…': 'Detectando…',
        'Each cheat only affects its own game; changes apply when the game starts.':
        'Cada truco solo afecta a su propio juego; los cambios se aplican al iniciar el juego.',
        'Every 5 seconds the log gets the frame rate, the slowest frame and how busy the GPU side of the port was. Turn it on before you report low FPS and send the log with where it happened.':
        'Cada 5 segundos el registro recibe la tasa de fotogramas, el fotograma más lento y cuánto trabajó la parte de GPU del port. Actívalo antes de informar de FPS bajos y envía el registro con el lugar donde ocurrió.',
        'Fixes that cost speed. Automatic turns each one on only where it helps; change one only when you see its problem.':
        'Correcciones que cuestan velocidad. Automático activa cada una solo donde ayuda; cambia una solo si ves su problema.',
        'Hero': 'Hero', 'Hidden trophy': 'Trofeo oculto',
        'How far the camera turns for a mouse movement; 1.00 is the default. Drag the slider or type a number (0.1 to 10) for a faster turn.':
        'Cuánto gira la cámara por un movimiento del ratón; 1.00 es el valor predeterminado. Arrastra el deslizador o escribe un número (0.1 a 10) para un giro más rápido.',
        'Infinite Ammo': 'Munición infinita', 'Low latency': 'Baja latencia',
        'No trophy list for this game. Set the game folder on the Game page (it needs sce_sys/trophy/trophy0N.trp).':
        'No hay lista de trofeos para este juego. Configura la carpeta del juego en la página Juego (necesita sce_sys/trophy/trophy0N.trp).',
        'NVIDIA Reflex on GeForce cards, AMD Anti-Lag 2 on Radeon cards (with a recent driver). The game waits to read the controller until the GPU is ready for the next frame, so what you press shows sooner. It helps most when the GPU is the limit; the FPS counter shows it when it is on.':
        'NVIDIA Reflex en tarjetas GeForce, AMD Anti-Lag 2 en tarjetas Radeon (con un driver reciente). El juego espera para leer el control hasta que la GPU está lista para el siguiente fotograma, así que lo que pulsas se muestra antes. Ayuda más cuando la GPU es el límite; el contador de FPS lo muestra cuando está activado.',
        'Only when the games are not in one collection folder (each dumped on its own). A game with a folder here is taken from it; the others from the collection folder above.':
        'Solo cuando los juegos no están en una sola carpeta de colección (cada uno volcado por separado). Un juego con carpeta aquí se toma de ella; los demás, de la carpeta de colección de arriba.',
        'Portrait': 'Vertical', 'Render resolution': 'Resolución de renderizado', 'Restore': 'Restaurar',
        'Save changes': 'Guardar cambios', 'Shortcut icon': 'Icono del acceso directo',
        'Shortcut name': 'Nombre del acceso directo', 'Show in the game': 'Mostrar en el juego',
        'Speakers': 'Altavoces', 'Stopping the game…': 'Deteniendo el juego…',
        'taskkill exited with code {}': 'taskkill terminó con el código {}', 'Testing…': 'Probando…',
        'Test vibration': 'Probar vibración',
        'The setting applies the next time the game starts.':
        'La configuración se aplica la próxima vez que se inicie el juego.',
        'The window the picture is shown in; fullscreen uses the screen. A picture of another size is scaled to fit (FSR 1 below when it is enlarged).':
        'La ventana donde se muestra la imagen; en pantalla completa se usa la pantalla. Una imagen de otro tamaño se escala para encajar (FSR 1 por debajo cuando se agranda).',
        'Trophies': 'Trofeos',
        'Ultrawide screens: the games draw a wider view (more at the sides) instead of stretching the 16:9 picture. "The shape of the window or screen" follows the window size below, or the screen in fullscreen.':
        'Pantallas ultrawide: los juegos dibujan una vista más ancha (más a los lados) en vez de estirar la imagen 16:9. "La forma de la ventana o pantalla" sigue el tamaño de la ventana de abajo, o la pantalla en pantalla completa.',
        'Vertical position': 'Posición vertical', 'Vibration': 'Vibración',
        'What the games are told the speakers are, which sets the choices in their Audio Output menu (stereo, 5.1, 7.1). Automatic follows the Windows speaker configuration of the default playback device; set it to 5.1 or 7.1 when the games only offer stereo.':
        'Lo que se les dice a los juegos que son los altavoces, lo que fija las opciones de su menú de salida de audio (estéreo, 5.1, 7.1). Automático sigue la configuración de altavoces de Windows del dispositivo de reproducción predeterminado; ponlo en 5.1 o 7.1 cuando los juegos solo ofrezcan estéreo.',
        'Write performance details to the log': 'Escribir detalles de rendimiento en el registro',
        'Zoom': 'Zoom',
        'Audio': 'Audio', 'Button pictures': 'Imágenes de los botones', 'Change image': 'Cambiar imagen',
        'Cheats': 'Trucos', 'Choose image': 'Elegir imagen', 'Collection banner': 'Banner de la colección',
        'Collection image': 'Imagen de la colección', 'Connect a controller, then detect again.':
        'Conecta un control y vuelve a detectar.',
        'Connected · Vibration test completed': 'Conectado · Prueba de vibración completada',
        'Connected · Vibration test failed': 'Conectado · Prueba de vibración fallida',
        "Continue and New Game go straight into the game: the game gets a local player name instead of 'signed out' and does not stop on the notice that friends' stats are not available. Nothing goes online.":
        "Continuar y Nueva partida entran directo al juego: el juego recibe un nombre de jugador local en vez de 'signed out' y no se detiene en el aviso de que las estadísticas de amigos no están disponibles. Nada se conecta a internet.",
        'Create shortcut': 'Crear acceso directo',
        'Drag an image here or click Choose image.': 'Arrastra una imagen aquí o pulsa Elegir imagen.',
        'Earned': 'Obtenido', 'Empty: the collection folder.': 'Vacío: la carpeta de la colección.',
        'Every trophy is earned.': 'Todos los trofeos están obtenidos.', 'Fixes': 'Correcciones',
        'Game controller': 'Control de juego', 'Header': 'Cabecera', 'Horizontal position': 'Posición horizontal',
        'Image files': 'Archivos de imagen', 'Infinite Health': 'Salud infinita', 'Locked': 'Bloqueado',
        'No controller detected': 'No se detectó ningún control', 'Not available': 'No disponible',
        'Nothing here yet.': 'Aquí no hay nada todavía.', 'Original icon': 'Icono original',
        'Separate game folders': 'Carpetas de juego separadas',
        "Skip the friends' stats notice": 'Omitir el aviso de estadísticas de amigos', 'Status': 'Estado',
        "Temporal anti-aliasing at the games' 1920 × 1080, with their own motion vectors: smoother edges and less shimmering than the games' own. DLSS needs a GeForce RTX; FSR 4 runs best on a Radeon RX 7000/9000 or a GeForce RTX 40/50. Intel XeSS runs on any GPU (best on Intel Arc).":
        'Antialiasing temporal a los 1920 × 1080 de los juegos, con sus propios vectores de movimiento: bordes más suaves y menos parpadeo que el de los juegos. DLSS necesita una GeForce RTX; FSR 4 va mejor en una Radeon RX 7000/9000 o una GeForce RTX 40/50. Intel XeSS funciona en cualquier GPU (mejor en Intel Arc).',
        'The folder of this game': 'La carpeta de este juego',
        'The folder with eboot.bin, big2-ps4_Shipping.elf and big3-ps4_Shipping.elf. Leave it empty if every game has a folder of its own, below.':
        'La carpeta con eboot.bin, big2-ps4_Shipping.elf y big3-ps4_Shipping.elf. Déjala vacía si cada juego tiene su propia carpeta, abajo.',
        "The games' own trophy lists. A trophy shows here, and as a notice in the game, when you earn it.":
        'Las listas de trofeos de los propios juegos. Un trofeo se muestra aquí, y como aviso en el juego, cuando lo consigues.',
        "The size the games draw at, so a 1440p or 4K screen gets a sharper picture, not an enlarged 1080p one. It needs more graphics memory and a faster GPU; the games' GPU memory limits the largest size.":
        'El tamaño al que dibujan los juegos, para que una pantalla 1440p o 4K tenga una imagen más nítida, no una de 1080p agrandada. Necesita más memoria gráfica y una GPU más rápida; la memoria GPU de los juegos limita el tamaño máximo.',
        'This image could not be opened: {}': 'No se pudo abrir esta imagen: {}',
        'Unavailable while the game is running.': 'No disponible mientras el juego está en ejecución.',
        'Use one image and adjust each Steam format separately.': 'Usa una imagen y ajusta cada formato de Steam por separado.',
        'Vibration intensity': 'Intensidad de vibración',
        'bb-probe.exe was not found.': 'No se encontró bb-probe.exe.',
        'Automatic (Windows)': 'Automático (Windows)', 'Play': 'Jugar', 'Stop': 'Detener',
        'Game': 'Juego', 'Display': 'Pantalla', 'Controls': 'Controles', 'Advanced': 'Avanzado',
        'Log': 'Registro', 'Library': 'Biblioteca', 'Double-click a cover to launch':
        'Haz doble clic en una portada para iniciar', 'Game folder': 'Carpeta del juego',
        'The folder with eboot.bin': 'La carpeta que contiene eboot.bin',
        'Saves folder': 'Carpeta de partidas', 'Console': 'Consola', 'Language': 'Idioma',
        'Launcher language': 'Idioma del launcher', 'Interface language': 'Idioma de la interfaz',
        'This changes only the launcher. The game language is selected on the Game page.':
        'Esto cambia solo el launcher. El idioma del juego se elige en la página Juego.',
        'Player name': 'Nombre del jugador',
        'Fullscreen': 'Pantalla completa', 'Presentation': 'Presentación',
        'Frame rate': 'Frecuencia de cuadros', 'Resolution': 'Resolución',
        'Window size': 'Tamaño de ventana', 'Upscaling': 'Reescalado',
        'Sharpening': 'Nitidez', 'Anti-aliasing': 'Suavizado de bordes',
        'Anti-aliasing sharpness': 'Nitidez del suavizado',
        'Frame generation': 'Generación de cuadros', 'Multiplier': 'Multiplicador',
        'Show the FPS counter': 'Mostrar contador de FPS', 'Mouse': 'Ratón',
        'Look around with the mouse': 'Mover la cámara con el ratón',
        'Mouse sensitivity': 'Sensibilidad del ratón',
        'Invert the mouse vertically': 'Invertir verticalmente el ratón',
        'Keyboard and mouse buttons': 'Teclado y botones del ratón',
        'Controller': 'Control', 'Default keys': 'Teclas predeterminadas',
        'Default controller buttons': 'Botones predeterminados del control',
        'Maintenance and options for testing.': 'Mantenimiento y opciones para pruebas.',
        'Close the launcher when the game starts': 'Cerrar el launcher al iniciar el juego',
        'Environment': 'Entorno', 'Shader cache': 'Caché de shaders', 'Updates': 'Actualizaciones',
        'Clear shader cache': 'Borrar caché de shaders',
        'Open the saves folder': 'Abrir carpeta de partidas',
        'Look for a new version when the launcher starts': 'Buscar actualizaciones al abrir el launcher',
        'Check for updates': 'Buscar actualizaciones', 'Releases page': 'Página de versiones',
        'Browse…': 'Examinar…', 'Open': 'Abrir', 'Add to Steam': 'Añadir a Steam',
        'Desktop shortcut': 'Acceso directo en el escritorio', 'Copy': 'Copiar',
        'Choose the game folder (the one with eboot.bin) on the Game page.':
        'Elige la carpeta del juego (la que contiene eboot.bin) en la página Juego.',
        'No game folder yet.': 'Aún no se ha elegido la carpeta del juego.',
        'The game is running.': 'El juego está en ejecución.',
        'Native port: the original PS4 game code runs directly on Windows.':
        'Port nativo: el código original de PS4 se ejecuta directamente en Windows.',
        'version': 'versión', 'version {}': 'versión {}',
        '\n— the game exited (code {}) —\n': '\n— el juego terminó (código {}) —\n',
        'AMD RCAS after FSR 1 (only while the image is enlarged).':
        'AMD RCAS después de FSR 1 (solo cuando se amplía la imagen).',
        'Choose the game folder with eboot.bin.': 'Elige la carpeta del juego que contiene eboot.bin.',
        'Click a box, then press a key or a mouse button (the wheel counts too). ✕ removes a binding. Each action can have two.':
        'Haz clic en una casilla y pulsa una tecla o botón del ratón (la rueda también cuenta). ✕ elimina una asignación. Cada acción puede tener dos.',
        'Close the game before updating.': 'Cierra el juego antes de actualizar.',
        'Compiled shaders are kept so the game does not stutter again. Clear the cache only when the picture is broken after an update.':
        'Los shaders compilados se conservan para evitar nuevos tirones. Borra la caché solo si la imagen falla después de una actualización.',
        'Could not add the game to Steam: {}': 'No se pudo añadir el juego a Steam: {}',
        'Could not check for updates: {}': 'No se pudo buscar actualizaciones: {}',
        'Could not install the update. Download it from the releases page.':
        'No se pudo instalar la actualización. Descárgala desde la página de versiones.',
        'Could not start: {}': 'No se pudo iniciar: {}',
        'Downloading version {}… {}%': 'Descargando la versión {}… {}%',
        'Empty: the user folder next to the launcher.': 'Vacío: se usará la carpeta user junto al launcher.',
        'Extra variables for the game, NAME=value separated by spaces.':
        'Variables adicionales para el juego, NOMBRE=valor separadas por espacios.',
        'FSR 1 keeps edges sharp when the image is enlarged; bilinear is softer.':
        'FSR 1 mantiene los bordes nítidos al ampliar la imagen; bilineal es más suave.',
        'FSR 3 makes one frame (2×). DLSS makes up to three on a GeForce RTX 50 (4×), one on an RTX 40.':
        'FSR 3 genera un cuadro (2×). DLSS genera hasta tres en una GeForce RTX 50 (4×) y uno en una RTX 40.',
        "Frames made between two of the game's, for smoother motion: 60 FPS shows as 120. Use Mailbox or Immediate presentation and a display of at least that refresh rate. Adds a little input latency; menus and cutscene videos are not generated. Use it with the 60 or 120 FPS frame rate: above about 165 FPS it pauses.":
        'Cuadros creados entre dos del juego para un movimiento más fluido: 60 FPS se muestran como 120. Usa presentación Mailbox o Inmediata y una pantalla con al menos esa frecuencia. Añade un poco de latencia; no se generan cuadros en menús ni cinemáticas. Úsalo con 60 o 120 FPS: por encima de unos 165 FPS se pausa.',
        "Gameplay keeps its normal speed at every setting; the cutscene videos always play at 60 FPS. Above your display's refresh rate use Mailbox or Immediate.":
        'El juego mantiene su velocidad normal con cualquier ajuste; las cinemáticas siempre se reproducen a 60 FPS. Por encima de la frecuencia de tu pantalla usa Mailbox o Inmediata.',
        'How far the camera turns for a mouse movement; 1.00 is the default.':
        'Cuánto gira la cámara con el movimiento del ratón; 1.00 es el valor predeterminado.',
        'How the game window is shown.': 'Cómo se muestra la ventana del juego.',
        'Install version {} now? The launcher closes, installs it and opens again. Saves and settings are kept.':
        '¿Instalar ahora la versión {}? El launcher se cerrará, la instalará y volverá a abrirse. Se conservarán las partidas y los ajustes.',
        'Invert the right stick vertically': 'Invertir verticalmente el stick derecho',
        'Keyboard, mouse and controller. They work together; changes apply when the game starts.':
        'Teclado, ratón y control. Funcionan a la vez; los cambios se aplican al iniciar el juego.',
        'Mailbox shows each frame as soon as it is ready without tearing; FIFO waits for the display.':
        'Mailbox muestra cada cuadro en cuanto está listo sin tearing; FIFO espera a la pantalla.',
        'Not in this folder: ': 'No está en esta carpeta: ',
        'Preparing the game; it opens in its own window…': 'Preparando el juego; se abrirá en su propia ventana…',
        'Press a key…': 'Pulsa una tecla…', 'Ready: {}': 'Listo: {}',
        'Set your game folder on the Game page': 'Elige la carpeta del juego en la página Juego',
        'Shader cache cleared. The next start stutters for a while as it is rebuilt.':
        'Caché de shaders borrada. El próximo inicio tendrá tirones mientras vuelve a generarse.',
        'Shortcut created on the desktop.': 'Acceso directo creado en el escritorio.',
        'Shown where the game uses the PSN name.': 'Se muestra donde el juego utiliza el nombre de PSN.',
        'Starting the next game of the collection…': 'Iniciando el siguiente juego de la colección…',
        'Steam did not close. Close it yourself and try again.': 'Steam no se cerró. Ciérralo e inténtalo de nuevo.',
        'Steam has to close while the game is added; it starts again afterwards. Close Steam now?':
        'Steam debe cerrarse mientras se añade el juego; después volverá a abrirse. ¿Cerrar Steam ahora?',
        'Steam was not found on this PC (or nobody has signed in to it yet).':
        'No se encontró Steam en este PC (o nadie ha iniciado sesión todavía).',
        "Temporal anti-aliasing at the games' 1920 × 1080, with their own motion vectors: smoother edges and less shimmering than the games' own. DLSS needs a GeForce RTX; FSR 4 runs best on a Radeon RX 7000/9000 or a GeForce RTX 40/50.":
        'Suavizado temporal a 1920 × 1080 con los vectores de movimiento del juego: bordes más suaves y menos parpadeo que el suavizado original. DLSS requiere una GeForce RTX; FSR 4 funciona mejor en Radeon RX 7000/9000 o GeForce RTX 40/50.',
        'The collection is in your Steam library. It starts with the settings saved in this launcher.':
        'La colección está en tu biblioteca de Steam. Se iniciará con los ajustes guardados en este launcher.',
        'The cursor stays in the game window; hold Left Alt (or switch windows) to free it. Insert opens the in-game settings menu.':
        'El cursor permanece en la ventana del juego; mantén Alt izquierdo (o cambia de ventana) para liberarlo. Insert abre los ajustes dentro del juego.',
        'The folder with eboot.bin, big2-ps4_Shipping.elf and big3-ps4_Shipping.elf.':
        'La carpeta con eboot.bin, big2-ps4_Shipping.elf y big3-ps4_Shipping.elf.',
        'The game stopped: {}': 'El juego se detuvo: {}',
        'The games render at 1920 × 1080. A larger window, or fullscreen on a 1440p or 4K screen, gets the image upscaled to fit.':
        'Los juegos renderizan a 1920 × 1080. En una ventana mayor o a pantalla completa en 1440p o 4K, la imagen se reescala para ajustarse.',
        'The language the PS4 would be set to; the games use it for text and speech.':
        'El idioma que tendría configurado la PS4; los juegos lo usan para el texto y las voces.',
        'This game is not in the chosen folder.': 'Este juego no está en la carpeta elegida.',
        'Update': 'Actualizar', 'Update failed: {}': 'La actualización falló: {}',
        'Version {} is available.': 'La versión {} está disponible.', "What's new": 'Novedades',
        'Where saves and the shader cache are kept': 'Dónde se guardan las partidas y la caché de shaders',
        'Which controller button gives each PS4 button (Xbox / PlayStation names).':
        'Qué botón del control corresponde a cada botón de PS4 (nombres de Xbox / PlayStation).',
        'You have the latest version ({}).': 'Tienes la versión más reciente ({}).',
        'Your display runs at {} Hz.': 'Tu pantalla funciona a {} Hz.',
        'Your own decrypted dump of the collection (CUSA02343, CUSA02320, …).':
        'Tu propia copia descifrada de la colección (CUSA02343, CUSA02320, …).',
        'by {}': 'por {}', 'see the Log page': 'consulta la página Registro',
    },
    'pt': {
        'Keep playing to find out how to earn it.':
        'Continue jogando para descobrir como obtê-lo.',
        'The pictures of buttons in menus and hints. Automatic shows your keys while you use the '
        'keyboard or mouse, Xbox buttons after an Xbox (or other) controller, and the PlayStation '
        'buttons after a PlayStation controller.':
        'As imagens dos botões nos menus e nas dicas. Automático mostra suas teclas enquanto você '
        'usa o teclado ou o mouse, os botões do Xbox com um controle do Xbox (ou outro) e os '
        'botões da PlayStation com um controle da PlayStation.',
        'Add collection to Steam': 'Adicionar a coleção à Steam', 'Adjust crop': 'Ajustar corte',
        'All': 'Todos', 'All files': 'Todos os arquivos', 'Aspect ratio': 'Proporção de aspecto',
        'Cancel': 'Cancelar', 'Checking vibration support…': 'Verificando o suporte a vibração…',
        'Connected · Vibration not supported': 'Conectado · Vibração não suportada',
        'Connected · Vibration supported': 'Conectado · Vibração suportada',
        'controller probe failed': 'falha ao testar o controle', 'Controller vibration': 'Vibração do controle',
        'Could not clear the shader cache: {}': 'Não foi possível limpar o cache de shaders: {}',
        'Could not detect the controller: {}': 'Não foi possível detectar o controle: {}',
        'Could not save the input configuration: {}': 'Não foi possível salvar a configuração de entrada: {}',
        'Could not stop the game: {}': 'Não foi possível parar o jogo: {}',
        'Detect controller': 'Detectar o controle', 'Detecting…': 'Detectando…',
        'Each cheat only affects its own game; changes apply when the game starts.':
        'Cada cheat afeta apenas o seu próprio jogo; as alterações valem quando o jogo começa.',
        'Every 5 seconds the log gets the frame rate, the slowest frame and how busy the GPU side of the port was. Turn it on before you report low FPS and send the log with where it happened.':
        'A cada 5 segundos o registro recebe a taxa de quadros, o quadro mais lento e quanto a parte de GPU do port trabalhou. Ative antes de relatar FPS baixo e envie o registro com o local onde aconteceu.',
        'Fixes that cost speed. Automatic turns each one on only where it helps; change one only when you see its problem.':
        'Correções que custam velocidade. O Automático liga cada uma só onde ajuda; mude uma só se você ver o problema dela.',
        'Hero': 'Hero', 'Hidden trophy': 'Troféu oculto',
        'How far the camera turns for a mouse movement; 1.00 is the default. Drag the slider or type a number (0.1 to 10) for a faster turn.':
        'O quanto a câmera gira por um movimento do mouse; 1.00 é o padrão. Arraste o controle deslizante ou digite um número (0.1 a 10) para um giro mais rápido.',
        'Infinite Ammo': 'Munição infinita', 'Low latency': 'Baixa latência',
        'No trophy list for this game. Set the game folder on the Game page (it needs sce_sys/trophy/trophy0N.trp).':
        'Sem lista de troféus para este jogo. Defina a pasta do jogo na página Jogo (precisa de sce_sys/trophy/trophy0N.trp).',
        'NVIDIA Reflex on GeForce cards, AMD Anti-Lag 2 on Radeon cards (with a recent driver). The game waits to read the controller until the GPU is ready for the next frame, so what you press shows sooner. It helps most when the GPU is the limit; the FPS counter shows it when it is on.':
        'NVIDIA Reflex em placas GeForce, AMD Anti-Lag 2 em placas Radeon (com um driver recente). O jogo espera para ler o controle até a GPU estar pronta para o próximo quadro, então o que você pressiona aparece mais cedo. Ajuda mais quando a GPU é o limite; o contador de FPS mostra quando está ativo.',
        'Only when the games are not in one collection folder (each dumped on its own). A game with a folder here is taken from it; the others from the collection folder above.':
        'Somente quando os jogos não estão em uma única pasta de coleção (cada um extraído separadamente). Um jogo com pasta aqui é tirado dela; os outros, da pasta de coleção acima.',
        'Portrait': 'Retrato', 'Render resolution': 'Resolução de renderização', 'Restore': 'Restaurar',
        'Save changes': 'Salvar alterações', 'Shortcut icon': 'Ícone do atalho',
        'Shortcut name': 'Nome do atalho', 'Show in the game': 'Mostrar no jogo',
        'Speakers': 'Alto-falantes', 'Stopping the game…': 'Parando o jogo…',
        'taskkill exited with code {}': 'taskkill saiu com o código {}', 'Testing…': 'Testando…',
        'Test vibration': 'Testar vibração',
        'The setting applies the next time the game starts.':
        'A configuração vale na próxima vez que o jogo começar.',
        'The window the picture is shown in; fullscreen uses the screen. A picture of another size is scaled to fit (FSR 1 below when it is enlarged).':
        'A janela em que a imagem é mostrada; em tela cheia usa a tela. Uma imagem de outro tamanho é redimensionada para caber (FSR 1 abaixo quando é ampliada).',
        'Trophies': 'Troféus',
        'Ultrawide screens: the games draw a wider view (more at the sides) instead of stretching the 16:9 picture. "The shape of the window or screen" follows the window size below, or the screen in fullscreen.':
        'Telas ultrawide: os jogos desenham uma visão mais larga (mais nas laterais) em vez de esticar a imagem 16:9. "O formato da janela ou tela" segue o tamanho da janela abaixo, ou a tela em tela cheia.',
        'Vertical position': 'Posição vertical', 'Vibration': 'Vibração',
        'What the games are told the speakers are, which sets the choices in their Audio Output menu (stereo, 5.1, 7.1). Automatic follows the Windows speaker configuration of the default playback device; set it to 5.1 or 7.1 when the games only offer stereo.':
        'O que os jogos são informados que os alto-falantes são, o que define as opções no menu de saída de áudio deles (estéreo, 5.1, 7.1). O Automático segue a configuração de alto-falantes do Windows do dispositivo de reprodução padrão; ponha em 5.1 ou 7.1 quando os jogos só oferecerem estéreo.',
        'Write performance details to the log': 'Escrever detalhes de desempenho no registro',
        'Zoom': 'Zoom',
        'Audio': 'Áudio', 'Button pictures': 'Imagens dos botões', 'Change image': 'Alterar imagem',
        'Cheats': 'Cheats', 'Choose image': 'Escolher imagem', 'Collection banner': 'Banner da coleção',
        'Collection image': 'Imagem da coleção', 'Connect a controller, then detect again.':
        'Conecte um controle e detecte novamente.',
        'Connected · Vibration test completed': 'Conectado · Teste de vibração concluído',
        'Connected · Vibration test failed': 'Conectado · Teste de vibração falhou',
        "Continue and New Game go straight into the game: the game gets a local player name instead of 'signed out' and does not stop on the notice that friends' stats are not available. Nothing goes online.":
        "Continuar e Novo jogo entram direto no jogo: o jogo recebe um nome de jogador local em vez de 'signed out' e não para no aviso de que as estatísticas de amigos não estão disponíveis. Nada vai online.",
        'Create shortcut': 'Criar atalho',
        'Drag an image here or click Choose image.': 'Arraste uma imagem aqui ou clique em Escolher imagem.',
        'Earned': 'Conquistado', 'Empty: the collection folder.': 'Vazio: a pasta da coleção.',
        'Every trophy is earned.': 'Todos os troféus foram conquistados.', 'Fixes': 'Correções',
        'Game controller': 'Controle de jogo', 'Header': 'Cabeçalho', 'Horizontal position': 'Posição horizontal',
        'Image files': 'Arquivos de imagem', 'Infinite Health': 'Vida infinita', 'Locked': 'Bloqueado',
        'No controller detected': 'Nenhum controle detectado', 'Not available': 'Indisponível',
        'Nothing here yet.': 'Nada aqui ainda.', 'Original icon': 'Ícone original',
        'Separate game folders': 'Pastas de jogo separadas',
        "Skip the friends' stats notice": 'Pular o aviso de estatísticas de amigos', 'Status': 'Status',
        "Temporal anti-aliasing at the games' 1920 × 1080, with their own motion vectors: smoother edges and less shimmering than the games' own. DLSS needs a GeForce RTX; FSR 4 runs best on a Radeon RX 7000/9000 or a GeForce RTX 40/50. Intel XeSS runs on any GPU (best on Intel Arc).":
        'Antialiasing temporal no 1920 × 1080 dos jogos, com os vetores de movimento deles: bordas mais suaves e menos cintilação que a dos jogos. DLSS precisa de uma GeForce RTX; FSR 4 vai melhor em uma Radeon RX 7000/9000 ou GeForce RTX 40/50. Intel XeSS roda em qualquer GPU (melhor na Intel Arc).',
        'The folder of this game': 'A pasta deste jogo',
        'The folder with eboot.bin, big2-ps4_Shipping.elf and big3-ps4_Shipping.elf. Leave it empty if every game has a folder of its own, below.':
        'A pasta com eboot.bin, big2-ps4_Shipping.elf e big3-ps4_Shipping.elf. Deixe vazia se cada jogo tem uma pasta própria, abaixo.',
        "The games' own trophy lists. A trophy shows here, and as a notice in the game, when you earn it.":
        'As listas de troféus dos próprios jogos. Um troféu aparece aqui, e como aviso no jogo, quando você o conquista.',
        "The size the games draw at, so a 1440p or 4K screen gets a sharper picture, not an enlarged 1080p one. It needs more graphics memory and a faster GPU; the games' GPU memory limits the largest size.":
        'O tamanho em que os jogos desenham, para que uma tela 1440p ou 4K tenha uma imagem mais nítida, não uma de 1080p ampliada. Precisa de mais memória gráfica e uma GPU mais rápida; a memória de GPU dos jogos limita o tamanho máximo.',
        'This image could not be opened: {}': 'Não foi possível abrir esta imagem: {}',
        'Unavailable while the game is running.': 'Indisponível enquanto o jogo está em execução.',
        'Use one image and adjust each Steam format separately.': 'Use uma imagem e ajuste cada formato da Steam separadamente.',
        'Vibration intensity': 'Intensidade da vibração',
        'bb-probe.exe was not found.': 'bb-probe.exe não foi encontrado.',
        'Automatic (Windows)': 'Automático (Windows)', 'Play': 'Jogar', 'Stop': 'Parar',
        'Game': 'Jogo', 'Display': 'Tela', 'Controls': 'Controles', 'Advanced': 'Avançado',
        'Log': 'Registro', 'Library': 'Biblioteca', 'Double-click a cover to launch':
        'Clique duas vezes em uma capa para iniciar', 'Game folder': 'Pasta do jogo',
        'The folder with eboot.bin': 'A pasta que contém eboot.bin',
        'Saves folder': 'Pasta de jogos salvos', 'Console': 'Console', 'Language': 'Idioma',
        'Launcher language': 'Idioma do launcher', 'Interface language': 'Idioma da interface',
        'This changes only the launcher. The game language is selected on the Game page.':
        'Isso altera apenas o launcher. O idioma do jogo é escolhido na página Jogo.',
        'Player name': 'Nome do jogador', 'Fullscreen': 'Tela cheia', 'Presentation': 'Apresentação',
        'Frame rate': 'Taxa de quadros', 'Resolution': 'Resolução',
        'Window size': 'Tamanho da janela', 'Upscaling': 'Redimensionamento',
        'Sharpening': 'Nitidez', 'Anti-aliasing': 'Antisserrilhamento',
        'Anti-aliasing sharpness': 'Nitidez do antisserrilhamento',
        'Frame generation': 'Geração de quadros', 'Multiplier': 'Multiplicador',
        'Show the FPS counter': 'Mostrar contador de FPS', 'Mouse': 'Mouse',
        'Look around with the mouse': 'Mover a câmera com o mouse',
        'Mouse sensitivity': 'Sensibilidade do mouse',
        'Invert the mouse vertically': 'Inverter o mouse verticalmente',
        'Keyboard and mouse buttons': 'Teclado e botões do mouse',
        'Controller': 'Controle', 'Default keys': 'Teclas padrão',
        'Default controller buttons': 'Botões padrão do controle',
        'Maintenance and options for testing.': 'Manutenção e opções para testes.',
        'Close the launcher when the game starts': 'Fechar o launcher ao iniciar o jogo',
        'Environment': 'Ambiente', 'Shader cache': 'Cache de shaders', 'Updates': 'Atualizações',
        'Clear shader cache': 'Limpar cache de shaders',
        'Open the saves folder': 'Abrir pasta de jogos salvos',
        'Look for a new version when the launcher starts': 'Procurar atualizações ao abrir o launcher',
        'Check for updates': 'Procurar atualizações', 'Releases page': 'Página de versões',
        'Browse…': 'Procurar…', 'Open': 'Abrir', 'Add to Steam': 'Adicionar à Steam',
        'Desktop shortcut': 'Atalho na área de trabalho', 'Copy': 'Copiar',
        'Choose the game folder (the one with eboot.bin) on the Game page.':
        'Escolha a pasta do jogo (a que contém eboot.bin) na página Jogo.',
        'No game folder yet.': 'Nenhuma pasta de jogo foi escolhida.',
        'The game is running.': 'O jogo está em execução.',
        'Native port: the original PS4 game code runs directly on Windows.':
        'Port nativo: o código original do jogo de PS4 é executado diretamente no Windows.',
        'version': 'versão', 'version {}': 'versão {}',
        '\n— the game exited (code {}) —\n': '\n— o jogo terminou (código {}) —\n',
        'AMD RCAS after FSR 1 (only while the image is enlarged).':
        'AMD RCAS após o FSR 1 (somente quando a imagem é ampliada).',
        'Choose the game folder with eboot.bin.': 'Escolha a pasta do jogo que contém eboot.bin.',
        'Click a box, then press a key or a mouse button (the wheel counts too). ✕ removes a binding. Each action can have two.':
        'Clique em uma caixa e pressione uma tecla ou botão do mouse (a roda também conta). ✕ remove uma atribuição. Cada ação pode ter duas.',
        'Close the game before updating.': 'Feche o jogo antes de atualizar.',
        'Compiled shaders are kept so the game does not stutter again. Clear the cache only when the picture is broken after an update.':
        'Os shaders compilados são mantidos para evitar novas travadas. Limpe o cache somente se a imagem apresentar problemas após uma atualização.',
        'Could not add the game to Steam: {}': 'Não foi possível adicionar o jogo à Steam: {}',
        'Could not check for updates: {}': 'Não foi possível procurar atualizações: {}',
        'Could not install the update. Download it from the releases page.':
        'Não foi possível instalar a atualização. Baixe-a na página de versões.',
        'Could not start: {}': 'Não foi possível iniciar: {}',
        'Downloading version {}… {}%': 'Baixando a versão {}… {}%',
        'Empty: the user folder next to the launcher.': 'Vazio: será usada a pasta user ao lado do launcher.',
        'Extra variables for the game, NAME=value separated by spaces.':
        'Variáveis adicionais para o jogo, NOME=valor separadas por espaços.',
        'FSR 1 keeps edges sharp when the image is enlarged; bilinear is softer.':
        'O FSR 1 mantém as bordas nítidas ao ampliar a imagem; bilinear é mais suave.',
        'FSR 3 makes one frame (2×). DLSS makes up to three on a GeForce RTX 50 (4×), one on an RTX 40.':
        'O FSR 3 gera um quadro (2×). O DLSS gera até três em uma GeForce RTX 50 (4×) e um em uma RTX 40.',
        "Frames made between two of the game's, for smoother motion: 60 FPS shows as 120. Use Mailbox or Immediate presentation and a display of at least that refresh rate. Adds a little input latency; menus and cutscene videos are not generated. Use it with the 60 or 120 FPS frame rate: above about 165 FPS it pauses.":
        'Quadros criados entre dois do jogo para um movimento mais suave: 60 FPS são exibidos como 120. Use apresentação Mailbox ou Imediata e uma tela com pelo menos essa taxa. Adiciona um pouco de latência; menus e vídeos não são gerados. Use com 60 ou 120 FPS: acima de cerca de 165 FPS ele pausa.',
        "Gameplay keeps its normal speed at every setting; the cutscene videos always play at 60 FPS. Above your display's refresh rate use Mailbox or Immediate.":
        'O jogo mantém a velocidade normal em qualquer configuração; os vídeos sempre rodam a 60 FPS. Acima da taxa da tela, use Mailbox ou Imediata.',
        'How far the camera turns for a mouse movement; 1.00 is the default.':
        'Quanto a câmera gira com o movimento do mouse; 1.00 é o padrão.',
        'How the game window is shown.': 'Como a janela do jogo é exibida.',
        'Install version {} now? The launcher closes, installs it and opens again. Saves and settings are kept.':
        'Instalar a versão {} agora? O launcher será fechado, instalará a versão e abrirá novamente. Jogos salvos e configurações serão mantidos.',
        'Invert the right stick vertically': 'Inverter o analógico direito verticalmente',
        'Keyboard, mouse and controller. They work together; changes apply when the game starts.':
        'Teclado, mouse e controle. Funcionam juntos; as alterações são aplicadas ao iniciar o jogo.',
        'Mailbox shows each frame as soon as it is ready without tearing; FIFO waits for the display.':
        'Mailbox mostra cada quadro assim que fica pronto, sem tearing; FIFO espera pela tela.',
        'Not in this folder: ': 'Não está nesta pasta: ',
        'Preparing the game; it opens in its own window…': 'Preparando o jogo; ele abrirá em sua própria janela…',
        'Press a key…': 'Pressione uma tecla…', 'Ready: {}': 'Pronto: {}',
        'Set your game folder on the Game page': 'Escolha a pasta do jogo na página Jogo',
        'Shader cache cleared. The next start stutters for a while as it is rebuilt.':
        'Cache de shaders limpo. A próxima inicialização terá travadas enquanto ele é recriado.',
        'Shortcut created on the desktop.': 'Atalho criado na área de trabalho.',
        'Shown where the game uses the PSN name.': 'Exibido onde o jogo usa o nome da PSN.',
        'Starting the next game of the collection…': 'Iniciando o próximo jogo da coleção…',
        'Steam did not close. Close it yourself and try again.': 'A Steam não fechou. Feche-a e tente novamente.',
        'Steam has to close while the game is added; it starts again afterwards. Close Steam now?':
        'A Steam precisa fechar enquanto o jogo é adicionado; ela abrirá novamente depois. Fechar a Steam agora?',
        'Steam was not found on this PC (or nobody has signed in to it yet).':
        'A Steam não foi encontrada neste PC (ou ninguém iniciou sessão ainda).',
        "Temporal anti-aliasing at the games' 1920 × 1080, with their own motion vectors: smoother edges and less shimmering than the games' own. DLSS needs a GeForce RTX; FSR 4 runs best on a Radeon RX 7000/9000 or a GeForce RTX 40/50.":
        'Antisserrilhamento temporal em 1920 × 1080 com os vetores de movimento dos jogos: bordas mais suaves e menos cintilação que o original. DLSS requer uma GeForce RTX; FSR 4 funciona melhor em Radeon RX 7000/9000 ou GeForce RTX 40/50.',
        'The collection is in your Steam library. It starts with the settings saved in this launcher.':
        'A coleção está na sua biblioteca Steam. Ela será iniciada com as configurações salvas neste launcher.',
        'The cursor stays in the game window; hold Left Alt (or switch windows) to free it. Insert opens the in-game settings menu.':
        'O cursor permanece na janela do jogo; segure Alt esquerdo (ou troque de janela) para liberá-lo. Insert abre as configurações dentro do jogo.',
        'The folder with eboot.bin, big2-ps4_Shipping.elf and big3-ps4_Shipping.elf.':
        'A pasta com eboot.bin, big2-ps4_Shipping.elf e big3-ps4_Shipping.elf.',
        'The game stopped: {}': 'O jogo parou: {}',
        'The games render at 1920 × 1080. A larger window, or fullscreen on a 1440p or 4K screen, gets the image upscaled to fit.':
        'Os jogos renderizam em 1920 × 1080. Em uma janela maior ou em tela cheia a 1440p ou 4K, a imagem é ampliada para caber.',
        'The language the PS4 would be set to; the games use it for text and speech.':
        'O idioma que estaria configurado no PS4; os jogos o usam para textos e vozes.',
        'This game is not in the chosen folder.': 'Este jogo não está na pasta escolhida.',
        'Update': 'Atualizar', 'Update failed: {}': 'A atualização falhou: {}',
        'Version {} is available.': 'A versão {} está disponível.', "What's new": 'Novidades',
        'Where saves and the shader cache are kept': 'Onde os jogos salvos e o cache de shaders são mantidos',
        'Which controller button gives each PS4 button (Xbox / PlayStation names).':
        'Qual botão do controle corresponde a cada botão do PS4 (nomes de Xbox / PlayStation).',
        'You have the latest version ({}).': 'Você tem a versão mais recente ({}).',
        'Your display runs at {} Hz.': 'Sua tela funciona a {} Hz.',
        'Your own decrypted dump of the collection (CUSA02343, CUSA02320, …).':
        'Seu próprio dump descriptografado da coleção (CUSA02343, CUSA02320, …).',
        'by {}': 'por {}', 'see the Log page': 'consulte a página Registro',
    },
    'fr': {
        'Keep playing to find out how to earn it.':
        'Continuez à jouer pour découvrir comment l’obtenir.',
        'The pictures of buttons in menus and hints. Automatic shows your keys while you use the '
        'keyboard or mouse, Xbox buttons after an Xbox (or other) controller, and the PlayStation '
        'buttons after a PlayStation controller.':
        'Les images des boutons dans les menus et les astuces. Automatique affiche vos touches '
        'quand vous utilisez le clavier ou la souris, les boutons Xbox avec une manette Xbox '
        '(ou une autre), et les boutons PlayStation avec une manette PlayStation.',
        'Add collection to Steam': 'Ajouter la collection à Steam', 'Adjust crop': 'Ajuster le recadrage',
        'All': 'Tous', 'All files': 'Tous les fichiers', 'Aspect ratio': 'Format d’image',
        'Cancel': 'Annuler', 'Checking vibration support…': 'Vérification de la prise en charge des vibrations…',
        'Connected · Vibration not supported': 'Connecté · Vibrations non prises en charge',
        'Connected · Vibration supported': 'Connecté · Vibrations prises en charge',
        'controller probe failed': 'échec de la détection de la manette', 'Controller vibration': 'Vibrations de la manette',
        'Could not clear the shader cache: {}': 'Impossible de vider le cache de shaders : {}',
        'Could not detect the controller: {}': 'Impossible de détecter la manette : {}',
        'Could not save the input configuration: {}': 'Impossible d’enregistrer la configuration des entrées : {}',
        'Could not stop the game: {}': 'Impossible d’arrêter le jeu : {}',
        'Detect controller': 'Détecter la manette', 'Detecting…': 'Détection…',
        'Each cheat only affects its own game; changes apply when the game starts.':
        'Chaque code de triche ne concerne que son jeu ; les changements s’appliquent au lancement du jeu.',
        'Every 5 seconds the log gets the frame rate, the slowest frame and how busy the GPU side of the port was. Turn it on before you report low FPS and send the log with where it happened.':
        'Toutes les 5 secondes, le journal reçoit la fréquence d’images, l’image la plus lente et l’activité du côté GPU du port. Activez-le avant de signaler des FPS bas et envoyez le journal avec l’endroit où c’est arrivé.',
        'Fixes that cost speed. Automatic turns each one on only where it helps; change one only when you see its problem.':
        'Corrections qui coûtent de la vitesse. Automatique active chacune uniquement là où elle aide ; n’en changez une que si vous voyez son problème.',
        'Hero': 'Hero', 'Hidden trophy': 'Trophée caché',
        'How far the camera turns for a mouse movement; 1.00 is the default. Drag the slider or type a number (0.1 to 10) for a faster turn.':
        'De combien la caméra tourne pour un mouvement de la souris ; 1.00 est la valeur par défaut. Faites glisser le curseur ou tapez un nombre (0.1 à 10) pour un mouvement plus rapide.',
        'Infinite Ammo': 'Munitions infinies', 'Low latency': 'Faible latence',
        'No trophy list for this game. Set the game folder on the Game page (it needs sce_sys/trophy/trophy0N.trp).':
        'Aucune liste de trophées pour ce jeu. Définissez le dossier du jeu sur la page Jeu (il faut sce_sys/trophy/trophy0N.trp).',
        'NVIDIA Reflex on GeForce cards, AMD Anti-Lag 2 on Radeon cards (with a recent driver). The game waits to read the controller until the GPU is ready for the next frame, so what you press shows sooner. It helps most when the GPU is the limit; the FPS counter shows it when it is on.':
        'NVIDIA Reflex sur les cartes GeForce, AMD Anti-Lag 2 sur les cartes Radeon (avec un pilote récent). Le jeu attend que le GPU soit prêt pour l’image suivante avant de lire la manette, donc ce que vous pressez s’affiche plus tôt. Cela aide surtout quand le GPU est la limite ; le compteur de FPS le montre quand c’est activé.',
        'Only when the games are not in one collection folder (each dumped on its own). A game with a folder here is taken from it; the others from the collection folder above.':
        'Uniquement quand les jeux ne sont pas dans un seul dossier de collection (chacun extrait séparément). Un jeu avec un dossier ici est pris depuis celui-ci ; les autres depuis le dossier de collection ci-dessus.',
        'Portrait': 'Portrait', 'Render resolution': 'Résolution de rendu', 'Restore': 'Restaurer',
        'Save changes': 'Enregistrer les modifications', 'Shortcut icon': 'Icône du raccourci',
        'Shortcut name': 'Nom du raccourci', 'Show in the game': 'Afficher dans le jeu',
        'Speakers': 'Haut-parleurs', 'Stopping the game…': 'Arrêt du jeu…',
        'taskkill exited with code {}': 'taskkill s’est terminé avec le code {}', 'Testing…': 'Test…',
        'Test vibration': 'Tester les vibrations',
        'The setting applies the next time the game starts.':
        'Le réglage s’applique au prochain lancement du jeu.',
        'The window the picture is shown in; fullscreen uses the screen. A picture of another size is scaled to fit (FSR 1 below when it is enlarged).':
        'La fenêtre où l’image est affichée ; en plein écran, c’est l’écran. Une image d’une autre taille est mise à l’échelle pour tenir (FSR 1 en dessous quand elle est agrandie).',
        'Trophies': 'Trophées',
        'Ultrawide screens: the games draw a wider view (more at the sides) instead of stretching the 16:9 picture. "The shape of the window or screen" follows the window size below, or the screen in fullscreen.':
        'Écrans ultra-larges : les jeux dessinent une vue plus large (plus sur les côtés) au lieu d’étirer l’image 16:9. « La forme de la fenêtre ou de l’écran » suit la taille de la fenêtre ci-dessous, ou l’écran en plein écran.',
        'Vertical position': 'Position verticale', 'Vibration': 'Vibrations',
        'What the games are told the speakers are, which sets the choices in their Audio Output menu (stereo, 5.1, 7.1). Automatic follows the Windows speaker configuration of the default playback device; set it to 5.1 or 7.1 when the games only offer stereo.':
        'Ce que les jeux croient être les haut-parleurs, ce qui fixe les choix de leur menu de sortie audio (stéréo, 5.1, 7.1). Automatique suit la configuration des haut-parleurs Windows du périphérique de lecture par défaut ; réglez sur 5.1 ou 7.1 quand les jeux ne proposent que la stéréo.',
        'Write performance details to the log': 'Écrire les détails de performance dans le journal',
        'Zoom': 'Zoom',
        'Audio': 'Audio', 'Button pictures': 'Images des boutons', 'Change image': 'Changer l’image',
        'Cheats': 'Codes de triche', 'Choose image': 'Choisir une image', 'Collection banner': 'Bannière de la collection',
        'Collection image': 'Image de la collection', 'Connect a controller, then detect again.':
        'Branchez une manette, puis détectez à nouveau.',
        'Connected · Vibration test completed': 'Connecté · Test des vibrations terminé',
        'Connected · Vibration test failed': 'Connecté · Test des vibrations échoué',
        "Continue and New Game go straight into the game: the game gets a local player name instead of 'signed out' and does not stop on the notice that friends' stats are not available. Nothing goes online.":
        "Continuer et Nouvelle partie entrent directement dans le jeu : le jeu reçoit un nom de joueur local au lieu de 'signed out' et ne s’arrête pas sur l’avis que les statistiques d’amis ne sont pas disponibles. Rien ne va en ligne.",
        'Create shortcut': 'Créer un raccourci',
        'Drag an image here or click Choose image.': 'Faites glisser une image ici ou cliquez sur Choisir une image.',
        'Earned': 'Obtenu', 'Empty: the collection folder.': 'Vide : le dossier de la collection.',
        'Every trophy is earned.': 'Tous les trophées sont obtenus.', 'Fixes': 'Corrections',
        'Game controller': 'Manette de jeu', 'Header': 'En-tête', 'Horizontal position': 'Position horizontale',
        'Image files': 'Fichiers d’image', 'Infinite Health': 'Santé infinie', 'Locked': 'Verrouillé',
        'No controller detected': 'Aucune manette détectée', 'Not available': 'Indisponible',
        'Nothing here yet.': 'Rien ici pour l’instant.', 'Original icon': 'Icône d’origine',
        'Separate game folders': 'Dossiers de jeu séparés',
        "Skip the friends' stats notice": 'Passer l’avis des statistiques d’amis', 'Status': 'Statut',
        "Temporal anti-aliasing at the games' 1920 × 1080, with their own motion vectors: smoother edges and less shimmering than the games' own. DLSS needs a GeForce RTX; FSR 4 runs best on a Radeon RX 7000/9000 or a GeForce RTX 40/50. Intel XeSS runs on any GPU (best on Intel Arc).":
        'Anticrénelage temporel au 1920 × 1080 des jeux, avec leurs propres vecteurs de mouvement : bords plus lisses et moins de scintillement que celui des jeux. DLSS demande une GeForce RTX ; FSR 4 tourne mieux sur une Radeon RX 7000/9000 ou une GeForce RTX 40/50. Intel XeSS fonctionne sur tout GPU (mieux sur Intel Arc).',
        'The folder of this game': 'Le dossier de ce jeu',
        'The folder with eboot.bin, big2-ps4_Shipping.elf and big3-ps4_Shipping.elf. Leave it empty if every game has a folder of its own, below.':
        'Le dossier avec eboot.bin, big2-ps4_Shipping.elf et big3-ps4_Shipping.elf. Laissez-le vide si chaque jeu a son propre dossier, ci-dessous.',
        "The games' own trophy lists. A trophy shows here, and as a notice in the game, when you earn it.":
        'Les listes de trophées des jeux eux-mêmes. Un trophée s’affiche ici, et en avis dans le jeu, quand vous l’obtenez.',
        "The size the games draw at, so a 1440p or 4K screen gets a sharper picture, not an enlarged 1080p one. It needs more graphics memory and a faster GPU; the games' GPU memory limits the largest size.":
        'La taille à laquelle les jeux dessinent, pour qu’un écran 1440p ou 4K ait une image plus nette, pas une image 1080p agrandie. Cela demande plus de mémoire graphique et un GPU plus rapide ; la mémoire GPU des jeux limite la plus grande taille.',
        'This image could not be opened: {}': 'Impossible d’ouvrir cette image : {}',
        'Unavailable while the game is running.': 'Indisponible pendant que le jeu tourne.',
        'Use one image and adjust each Steam format separately.': 'Utilisez une image et ajustez chaque format Steam séparément.',
        'Vibration intensity': 'Intensité des vibrations',
        'bb-probe.exe was not found.': 'bb-probe.exe n’a pas été trouvé.',
        'Automatic (Windows)': 'Automatique (Windows)', 'Play': 'Jouer', 'Stop': 'Arrêter',
        'Game': 'Jeu', 'Display': 'Affichage', 'Controls': 'Commandes', 'Advanced': 'Avancé',
        'Log': 'Journal', 'Library': 'Bibliothèque', 'Double-click a cover to launch':
        'Double-cliquez sur une jaquette pour lancer', 'Game folder': 'Dossier du jeu',
        'The folder with eboot.bin': 'Le dossier contenant eboot.bin',
        'Saves folder': 'Dossier des sauvegardes', 'Console': 'Console', 'Language': 'Langue',
        'Launcher language': 'Langue du launcher', 'Interface language': "Langue de l’interface",
        'This changes only the launcher. The game language is selected on the Game page.':
        'Cela change uniquement le launcher. La langue du jeu se choisit sur la page Jeu.',
        'Player name': 'Nom du joueur', 'Fullscreen': 'Plein écran', 'Presentation': 'Présentation',
        'Frame rate': "Fréquence d’images", 'Resolution': 'Résolution',
        'Window size': 'Taille de la fenêtre', 'Upscaling': 'Mise à l’échelle',
        'Sharpening': 'Netteté', 'Anti-aliasing': 'Anticrénelage',
        'Anti-aliasing sharpness': "Netteté de l’anticrénelage",
        'Frame generation': "Génération d’images", 'Multiplier': 'Multiplicateur',
        'Show the FPS counter': 'Afficher le compteur de FPS', 'Mouse': 'Souris',
        'Look around with the mouse': 'Orienter la caméra avec la souris',
        'Mouse sensitivity': 'Sensibilité de la souris',
        'Invert the mouse vertically': 'Inverser verticalement la souris',
        'Keyboard and mouse buttons': 'Clavier et boutons de la souris',
        'Controller': 'Manette', 'Default keys': 'Touches par défaut',
        'Default controller buttons': 'Boutons de manette par défaut',
        'Maintenance and options for testing.': 'Maintenance et options de test.',
        'Close the launcher when the game starts': 'Fermer le launcher au démarrage du jeu',
        'Environment': 'Environnement', 'Shader cache': 'Cache des shaders', 'Updates': 'Mises à jour',
        'Clear shader cache': 'Vider le cache des shaders',
        'Open the saves folder': 'Ouvrir le dossier des sauvegardes',
        'Look for a new version when the launcher starts': 'Rechercher les mises à jour au démarrage du launcher',
        'Check for updates': 'Rechercher les mises à jour', 'Releases page': 'Page des versions',
        'Browse…': 'Parcourir…', 'Open': 'Ouvrir', 'Add to Steam': 'Ajouter à Steam',
        'Desktop shortcut': 'Raccourci sur le bureau', 'Copy': 'Copier',
        'Choose the game folder (the one with eboot.bin) on the Game page.':
        'Choisissez le dossier du jeu (celui qui contient eboot.bin) sur la page Jeu.',
        'No game folder yet.': "Aucun dossier de jeu n’a encore été choisi.",
        'The game is running.': 'Le jeu est en cours d’exécution.',
        'Native port: the original PS4 game code runs directly on Windows.':
        'Portage natif : le code original du jeu PS4 s’exécute directement sous Windows.',
        'version': 'version', 'version {}': 'version {}',
        '\n— the game exited (code {}) —\n': '\n— le jeu s’est terminé (code {}) —\n',
        'AMD RCAS after FSR 1 (only while the image is enlarged).':
        "AMD RCAS après FSR 1 (uniquement lorsque l’image est agrandie).",
        'Choose the game folder with eboot.bin.': 'Choisissez le dossier du jeu contenant eboot.bin.',
        'Click a box, then press a key or a mouse button (the wheel counts too). ✕ removes a binding. Each action can have two.':
        'Cliquez sur une case, puis appuyez sur une touche ou un bouton de souris (la molette compte aussi). ✕ supprime une attribution. Chaque action peut en avoir deux.',
        'Close the game before updating.': 'Fermez le jeu avant la mise à jour.',
        'Compiled shaders are kept so the game does not stutter again. Clear the cache only when the picture is broken after an update.':
        "Les shaders compilés sont conservés pour éviter de nouvelles saccades. Videz le cache uniquement si l’image présente des défauts après une mise à jour.",
        'Could not add the game to Steam: {}': "Impossible d’ajouter le jeu à Steam : {}",
        'Could not check for updates: {}': 'Impossible de rechercher les mises à jour : {}',
        'Could not install the update. Download it from the releases page.':
        'Impossible d’installer la mise à jour. Téléchargez-la depuis la page des versions.',
        'Could not start: {}': 'Impossible de démarrer : {}',
        'Downloading version {}… {}%': 'Téléchargement de la version {}… {} %',
        'Empty: the user folder next to the launcher.': 'Vide : le dossier user à côté du launcher sera utilisé.',
        'Extra variables for the game, NAME=value separated by spaces.':
        'Variables supplémentaires pour le jeu, NOM=valeur séparées par des espaces.',
        'FSR 1 keeps edges sharp when the image is enlarged; bilinear is softer.':
        "FSR 1 conserve des contours nets lors de l’agrandissement ; le bilinéaire est plus doux.",
        'FSR 3 makes one frame (2×). DLSS makes up to three on a GeForce RTX 50 (4×), one on an RTX 40.':
        'FSR 3 génère une image (2×). DLSS en génère jusqu’à trois sur une GeForce RTX 50 (4×) et une sur une RTX 40.',
        "Frames made between two of the game's, for smoother motion: 60 FPS shows as 120. Use Mailbox or Immediate presentation and a display of at least that refresh rate. Adds a little input latency; menus and cutscene videos are not generated. Use it with the 60 or 120 FPS frame rate: above about 165 FPS it pauses.":
        'Images créées entre deux images du jeu pour un mouvement plus fluide : 60 FPS sont affichées comme 120. Utilisez la présentation Mailbox ou Immédiate et un écran ayant au moins cette fréquence. Cela ajoute un peu de latence ; les menus et les cinématiques ne sont pas générés. Utilisez-la à 60 ou 120 FPS : au-dessus d’environ 165 FPS, elle se met en pause.',
        "Gameplay keeps its normal speed at every setting; the cutscene videos always play at 60 FPS. Above your display's refresh rate use Mailbox or Immediate.":
        'Le jeu conserve sa vitesse normale avec chaque réglage ; les cinématiques sont toujours lues à 60 FPS. Au-dessus de la fréquence de votre écran, utilisez Mailbox ou Immédiate.',
        'How far the camera turns for a mouse movement; 1.00 is the default.':
        'Amplitude de rotation de la caméra selon le mouvement de la souris ; 1.00 est la valeur par défaut.',
        'How the game window is shown.': 'Mode d’affichage de la fenêtre du jeu.',
        'Install version {} now? The launcher closes, installs it and opens again. Saves and settings are kept.':
        'Installer la version {} maintenant ? Le launcher se fermera, installera la version puis se rouvrira. Les sauvegardes et réglages seront conservés.',
        'Invert the right stick vertically': 'Inverser verticalement le stick droit',
        'Keyboard, mouse and controller. They work together; changes apply when the game starts.':
        'Clavier, souris et manette. Ils fonctionnent ensemble ; les changements s’appliquent au démarrage du jeu.',
        'Mailbox shows each frame as soon as it is ready without tearing; FIFO waits for the display.':
        'Mailbox affiche chaque image dès qu’elle est prête, sans déchirement ; FIFO attend l’écran.',
        'Not in this folder: ': 'Absent de ce dossier : ',
        'Preparing the game; it opens in its own window…': 'Préparation du jeu ; il s’ouvrira dans sa propre fenêtre…',
        'Press a key…': 'Appuyez sur une touche…', 'Ready: {}': 'Prêt : {}',
        'Set your game folder on the Game page': 'Choisissez le dossier du jeu sur la page Jeu',
        'Shader cache cleared. The next start stutters for a while as it is rebuilt.':
        'Cache des shaders vidé. Le prochain démarrage aura des saccades pendant sa reconstruction.',
        'Shortcut created on the desktop.': 'Raccourci créé sur le bureau.',
        'Shown where the game uses the PSN name.': 'Affiché lorsque le jeu utilise le nom PSN.',
        'Starting the next game of the collection…': 'Démarrage du prochain jeu de la collection…',
        'Steam did not close. Close it yourself and try again.': 'Steam ne s’est pas fermé. Fermez-le et réessayez.',
        'Steam has to close while the game is added; it starts again afterwards. Close Steam now?':
        'Steam doit se fermer pendant l’ajout du jeu ; il redémarrera ensuite. Fermer Steam maintenant ?',
        'Steam was not found on this PC (or nobody has signed in to it yet).':
        'Steam est introuvable sur ce PC (ou personne ne s’y est encore connecté).',
        "Temporal anti-aliasing at the games' 1920 × 1080, with their own motion vectors: smoother edges and less shimmering than the games' own. DLSS needs a GeForce RTX; FSR 4 runs best on a Radeon RX 7000/9000 or a GeForce RTX 40/50.":
        'Anticrénelage temporel à 1920 × 1080 avec les vecteurs de mouvement des jeux : contours plus doux et moins de scintillement que le réglage d’origine. DLSS nécessite une GeForce RTX ; FSR 4 fonctionne mieux sur Radeon RX 7000/9000 ou GeForce RTX 40/50.',
        'The collection is in your Steam library. It starts with the settings saved in this launcher.':
        'La collection est dans votre bibliothèque Steam. Elle démarrera avec les réglages enregistrés dans ce launcher.',
        'The cursor stays in the game window; hold Left Alt (or switch windows) to free it. Insert opens the in-game settings menu.':
        'Le curseur reste dans la fenêtre du jeu ; maintenez Alt gauche (ou changez de fenêtre) pour le libérer. Insert ouvre les réglages dans le jeu.',
        'The folder with eboot.bin, big2-ps4_Shipping.elf and big3-ps4_Shipping.elf.':
        'Le dossier contenant eboot.bin, big2-ps4_Shipping.elf et big3-ps4_Shipping.elf.',
        'The game stopped: {}': 'Le jeu s’est arrêté : {}',
        'The games render at 1920 × 1080. A larger window, or fullscreen on a 1440p or 4K screen, gets the image upscaled to fit.':
        'Les jeux sont rendus en 1920 × 1080. Dans une fenêtre plus grande ou en plein écran sur un écran 1440p ou 4K, l’image est agrandie pour s’adapter.',
        'The language the PS4 would be set to; the games use it for text and speech.':
        'La langue qui serait configurée sur la PS4 ; les jeux l’utilisent pour les textes et les voix.',
        'This game is not in the chosen folder.': 'Ce jeu ne se trouve pas dans le dossier choisi.',
        'Update': 'Mettre à jour', 'Update failed: {}': 'Échec de la mise à jour : {}',
        'Version {} is available.': 'La version {} est disponible.', "What's new": 'Nouveautés',
        'Where saves and the shader cache are kept': 'Emplacement des sauvegardes et du cache des shaders',
        'Which controller button gives each PS4 button (Xbox / PlayStation names).':
        'Bouton de la manette correspondant à chaque bouton PS4 (noms Xbox / PlayStation).',
        'You have the latest version ({}).': 'Vous avez la dernière version ({}).',
        'Your display runs at {} Hz.': 'Votre écran fonctionne à {} Hz.',
        'Your own decrypted dump of the collection (CUSA02343, CUSA02320, …).':
        'Votre propre dump déchiffré de la collection (CUSA02343, CUSA02320, …).',
        'by {}': 'par {}', 'see the Log page': 'consultez la page Journal',
    },
}

for _code, _translations in EXTRA_TRANSLATIONS.items():
    TRANSLATIONS[_code] = {**shared_translations(_code), **_translations}


def translate(language, text):
    return TRANSLATIONS.get(language, {}).get(text, text)
