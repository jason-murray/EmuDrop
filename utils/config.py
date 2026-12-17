import os
import sys
import json

def _button_value(value):
    """Return a mapped control as the number SDL reports for it.

    Button numbers pass through. A d-pad recorded as a hat direction
    ([x, y], as pygame reports it) becomes SDL's hat value.
    """
    if isinstance(value, (list, tuple)) and len(value) == 2:
        x, y = value
        hat = 0
        if y > 0:
            hat |= 1  # SDL_HAT_UP
        if x > 0:
            hat |= 2  # SDL_HAT_RIGHT
        if y < 0:
            hat |= 4  # SDL_HAT_DOWN
        if x < 0:
            hat |= 8  # SDL_HAT_LEFT
        return hat
    return value

class Config:
    """Application configuration settings"""
    # Application metadata
    APP_NAME = "EmuDrop" 
    
    # Base screen settings (reference resolution)
    BASE_SCREEN_WIDTH = 1280
    BASE_SCREEN_HEIGHT = 720
    
    # Current screen settings
    SCREEN_WIDTH = 1280
    SCREEN_HEIGHT = 720
    
    # Scaling factors
    SCALE_X = SCREEN_WIDTH / BASE_SCREEN_WIDTH
    SCALE_Y = SCREEN_HEIGHT / BASE_SCREEN_HEIGHT
    SCALE_FACTOR = min(SCALE_X, SCALE_Y)  # Use minimum to maintain aspect ratio
    
    FPS_LIMIT_LOW_POWER = 30  # Lower FPS limit for devices like Trimui Smart Pro
    FRAME_TIME = int(1000 / FPS_LIMIT_LOW_POWER)  # Frame time in milliseconds (33.33ms for 30 FPS)
    REDRAW_FRAMES = 3  # Frames presented after each state change
    # Drawing only on state changes leaves the screen stale on some devices
    # (RG40XX H under Knulli), so every frame is drawn unless this is set.
    RENDER_ON_DEMAND = False
    INPUT_LOG_LIMIT = 80  # Controller events written to the log per run

    # Directory paths
    BASE_DIR = os.path.abspath(os.path.dirname(sys.argv[0]))
    ASSETS_DIR = os.path.join(BASE_DIR, 'assets')
    DOWNLOAD_DIR = os.path.join(BASE_DIR, "downloads")  # For temporary downloads
    
    IMAGES_DIR = os.path.join(ASSETS_DIR, 'images')
    IMAGES_CONTROLS_DIR = os.path.join(IMAGES_DIR, 'controls')
    IMAGES_CONSOLES_DIR = os.path.join(IMAGES_DIR, 'consoles')
    IMAGES_CACHE_DIR = os.path.join(IMAGES_DIR, 'cache')
    FONTS_DIR = os.path.join(ASSETS_DIR, 'fonts')
    DEFAULT_IMAGE_PATH = os.path.join(IMAGES_DIR, 'default_image.png')

    # Load System OS
    with open(os.path.join(ASSETS_DIR, 'settings.json'), 'r') as f:
        SYSTEMS_OS = json.loads(f.read()).get('os', 'stock')
    
    # Load System Mapping
    with open(os.path.join(ASSETS_DIR, 'systems.json'), 'r') as f:
        SYSTEMS_MAPPING = json.loads(f.read())
    
    # Load Scrapper Config
    with open(os.path.join(ASSETS_DIR, 'settings.json'), 'r') as f:
        scrapper = json.loads(f.read())['scrapper']
        SCRAPER_API_MEDIA_TYPE = scrapper['SCRAPER_API_MEDIA_TYPE']
        SCRAPER_API_MEDIA_WIDTH = scrapper['SCRAPER_API_MEDIA_WIDTH']
        SCRAPER_API_MEDIA_HEIGHT = scrapper['SCRAPER_API_MEDIA_HEIGHT']
        SCRAPER_API_SOFTNAME = scrapper['SCRAPER_API_SOFTNAME']
        SCRAPER_ENCODED_API_USERNAME = scrapper['SCRAPER_ENCODED_API_USERNAME']
        SCRAPER_ENCODED_API_PASSWORD = scrapper['SCRAPER_ENCODED_API_PASSWORD']
        SCRAPER_API_USERSSID = scrapper['SCRAPER_API_USERSSID']
        SCRAPER_API_SSPASS = scrapper['SCRAPER_API_SSPASS']
    
    # Font settings
    BASE_FONT_SIZE = 24
    FONT_SIZE = int(BASE_FONT_SIZE * SCALE_FACTOR)
    FONT_NAME = "arial.ttf"

    # Logging settings
    LOG_FILE = f'{APP_NAME}.log'
    LOG_LEVEL = 'INFO'
    
    GAMES_PER_PAGE = 10
    CARDS_PER_ROW = 3
    CARDS_PER_PAGE = 9
    
    # Card dimensions (scaled)
    BASE_CARD_WIDTH = 250
    BASE_CARD_HEIGHT = 180
    BASE_CARD_IMAGE_HEIGHT = 120
    BASE_GRID_SPACING = 10
    
    CARD_WIDTH = int(BASE_CARD_WIDTH * SCALE_FACTOR)
    CARD_HEIGHT = int(BASE_CARD_HEIGHT * SCALE_FACTOR)
    CARD_IMAGE_HEIGHT = int(BASE_CARD_IMAGE_HEIGHT * SCALE_FACTOR)
    GRID_SPACING = int(BASE_GRID_SPACING * SCALE_FACTOR)

    # Game list settings (scaled)
    BASE_GAME_LIST_ITEM_HEIGHT = 40
    BASE_GAME_LIST_SPACING = 12
    BASE_GAME_LIST_WIDTH = 450
    BASE_GAME_LIST_START_Y = 120
    BASE_GAME_LIST_IMAGE_SIZE = 400
    BASE_GAME_LIST_CARD_PADDING = 20
    BASE_GAME_LIST_SPACING_BETWEEN = 120
    
    GAME_LIST_ITEM_HEIGHT = int(BASE_GAME_LIST_ITEM_HEIGHT * SCALE_FACTOR)
    GAME_LIST_SPACING = int(BASE_GAME_LIST_SPACING * SCALE_FACTOR)
    GAME_LIST_WIDTH = int(BASE_GAME_LIST_WIDTH * SCALE_FACTOR)
    GAME_LIST_START_Y = int(BASE_GAME_LIST_START_Y * SCALE_FACTOR)
    GAME_LIST_IMAGE_SIZE = int(BASE_GAME_LIST_IMAGE_SIZE * SCALE_FACTOR)
    GAME_LIST_CARD_PADDING = int(BASE_GAME_LIST_CARD_PADDING * SCALE_FACTOR)
    GAME_LIST_SPACING_BETWEEN = int(BASE_GAME_LIST_SPACING_BETWEEN * SCALE_FACTOR)

    # Control guide settings (scaled)
    BASE_CONTROL_SIZE = 75
    BASE_CONTROL_SPACING = 80
    BASE_CONTROL_MARGIN = 80
    BASE_CONTROL_BOTTOM_MARGIN = 60
    
    CONTROL_SIZE = int(BASE_CONTROL_SIZE * SCALE_FACTOR)
    CONTROL_SPACING = int(BASE_CONTROL_SPACING * SCALE_FACTOR)
    CONTROL_MARGIN = int(BASE_CONTROL_MARGIN * SCALE_FACTOR)
    CONTROL_BOTTOM_MARGIN = int(BASE_CONTROL_BOTTOM_MARGIN * SCALE_FACTOR)

    # Dialog settings (scaled)
    BASE_DIALOG_WIDTH = 600
    BASE_DIALOG_HEIGHT = 300
    BASE_DIALOG_PADDING = 40
    BASE_DIALOG_LINE_HEIGHT = 30
    BASE_DIALOG_TITLE_MARGIN = 40
    BASE_DIALOG_MESSAGE_MARGIN = 50
    BASE_DIALOG_BUTTON_Y = 220
    BASE_DIALOG_BUTTON_X = 250
    BASE_DIALOG_BUTTON_WIDTH = 100
    
    DIALOG_WIDTH = int(BASE_DIALOG_WIDTH * SCALE_FACTOR)
    DIALOG_HEIGHT = int(BASE_DIALOG_HEIGHT * SCALE_FACTOR)
    DIALOG_PADDING = int(BASE_DIALOG_PADDING * SCALE_FACTOR)
    DIALOG_LINE_HEIGHT = int(BASE_DIALOG_LINE_HEIGHT * SCALE_FACTOR)
    DIALOG_TITLE_MARGIN = int(BASE_DIALOG_TITLE_MARGIN * SCALE_FACTOR)
    DIALOG_MESSAGE_MARGIN = int(BASE_DIALOG_MESSAGE_MARGIN * SCALE_FACTOR)
    DIALOG_BUTTON_Y = int(BASE_DIALOG_BUTTON_Y * SCALE_FACTOR)
    DIALOG_BUTTON_X = int(BASE_DIALOG_BUTTON_X * SCALE_FACTOR)
    DIALOG_BUTTON_WIDTH = int(BASE_DIALOG_BUTTON_WIDTH * SCALE_FACTOR)

    # Image cache settings
    IMAGE_CACHE_MAX_SIZE_MB = 500
    IMAGE_DOWNLOAD_MAX_RETRIES = 3
    IMAGE_DOWNLOAD_RETRY_DELAYS = [1, 3, 5]  # Delays between retries in seconds
    IMAGE_DOWNLOAD_TIMEOUT = (3, 10)  # (connect timeout, read timeout)
    
    # Loading button mapping
    with open(os.path.join(ASSETS_DIR, 'settings.json'), 'r') as f:
        buttons = {name: _button_value(value)
                   for name, value in json.loads(f.read())['keyMapping'].items()}
        # Controller button mapping
        CONTROLLER_BUTTON_A = buttons['CONTROLLER_BUTTON_A']      
        CONTROLLER_BUTTON_B = buttons['CONTROLLER_BUTTON_B']     
        CONTROLLER_BUTTON_X = buttons['CONTROLLER_BUTTON_X']      
        CONTROLLER_BUTTON_Y = buttons['CONTROLLER_BUTTON_Y']    
        CONTROLLER_BUTTON_L = buttons['CONTROLLER_BUTTON_L']   
        CONTROLLER_BUTTON_R = buttons['CONTROLLER_BUTTON_R']     
        CONTROLLER_BUTTON_SELECT = buttons['CONTROLLER_BUTTON_SELECT'] 
        CONTROLLER_BUTTON_START = buttons['CONTROLLER_BUTTON_START']  
        
        # D-pad button mappings
        CONTROLLER_BUTTON_UP = buttons['CONTROLLER_BUTTON_UP']     
        CONTROLLER_BUTTON_DOWN = buttons['CONTROLLER_BUTTON_DOWN']   
        CONTROLLER_BUTTON_LEFT = buttons['CONTROLLER_BUTTON_LEFT']  
        CONTROLLER_BUTTON_RIGHT = buttons['CONTROLLER_BUTTON_RIGHT'] 

    CONTROLLER_BUTTON_REPEAT_RATE = 250
    # A direction arriving from both the keyboard and the d-pad within this
    # many milliseconds is one press reported twice (the OS maps pad to keys)
    DUPLICATE_DIRECTION_WINDOW = 150
    
    # Animation settings
    ANIMATION_DURATION = 300  # milliseconds
    LOADING_ANIMATION_SPEED = 100  # milliseconds per frame
    IMAGE_LOAD_DELAY = 500  # milliseconds to wait before loading game images

    # Download view settings (scaled)
    BASE_DOWNLOAD_VIEW_START_Y = 70
    BASE_DOWNLOAD_VIEW_ITEM_HEIGHT = 110
    BASE_DOWNLOAD_VIEW_SPACING = 15
    BASE_DOWNLOAD_VIEW_PROGRESS_BAR_HEIGHT = 16
    BASE_DOWNLOAD_VIEW_SIDE_PADDING = 30
    BASE_DOWNLOAD_VIEW_INNER_PADDING = 20
    BASE_DOWNLOAD_VIEW_TEXT_PADDING = 40
    BASE_DOWNLOAD_VIEW_TEXT_START_X = 40
    BASE_DOWNLOAD_VIEW_TEXT_Y_OFFSET = 45
    BASE_DOWNLOAD_VIEW_SPEED_X_OFFSET = 180
    BASE_DOWNLOAD_VIEW_SIZE_X_OFFSET = 450
    BASE_DOWNLOAD_VIEW_ETA_X_OFFSET = 700
    BASE_DOWNLOAD_VIEW_TEXT_SPACING = 30  # Base spacing between text elements
    BASE_DOWNLOAD_VIEW_MIN_TEXT_SPACING = 20  # Minimum spacing between text elements
    BASE_DOWNLOAD_VIEW_MAX_TEXT_SPACING = 50  # Maximum spacing between text elements
    
    DOWNLOAD_VIEW_START_Y = int(BASE_DOWNLOAD_VIEW_START_Y * SCALE_FACTOR)
    DOWNLOAD_VIEW_ITEM_HEIGHT = int(BASE_DOWNLOAD_VIEW_ITEM_HEIGHT * SCALE_FACTOR)
    DOWNLOAD_VIEW_SPACING = int(BASE_DOWNLOAD_VIEW_SPACING * SCALE_FACTOR)
    DOWNLOAD_VIEW_PROGRESS_BAR_HEIGHT = int(BASE_DOWNLOAD_VIEW_PROGRESS_BAR_HEIGHT * SCALE_FACTOR)
    DOWNLOAD_VIEW_SIDE_PADDING = int(BASE_DOWNLOAD_VIEW_SIDE_PADDING * SCALE_FACTOR)
    DOWNLOAD_VIEW_INNER_PADDING = int(BASE_DOWNLOAD_VIEW_INNER_PADDING * SCALE_FACTOR)
    DOWNLOAD_VIEW_TEXT_PADDING = int(BASE_DOWNLOAD_VIEW_TEXT_PADDING * SCALE_FACTOR)
    DOWNLOAD_VIEW_TEXT_START_X = int(BASE_DOWNLOAD_VIEW_TEXT_START_X * SCALE_FACTOR)
    DOWNLOAD_VIEW_TEXT_Y_OFFSET = int(BASE_DOWNLOAD_VIEW_TEXT_Y_OFFSET * SCALE_FACTOR)
    DOWNLOAD_VIEW_SPEED_X_OFFSET = int(BASE_DOWNLOAD_VIEW_SPEED_X_OFFSET * SCALE_FACTOR)
    DOWNLOAD_VIEW_SIZE_X_OFFSET = int(BASE_DOWNLOAD_VIEW_SIZE_X_OFFSET * SCALE_FACTOR)
    DOWNLOAD_VIEW_ETA_X_OFFSET = int(BASE_DOWNLOAD_VIEW_ETA_X_OFFSET * SCALE_FACTOR)
    DOWNLOAD_VIEW_TEXT_SPACING = int(BASE_DOWNLOAD_VIEW_TEXT_SPACING * SCALE_FACTOR)
    DOWNLOAD_VIEW_MIN_TEXT_SPACING = int(BASE_DOWNLOAD_VIEW_MIN_TEXT_SPACING * SCALE_FACTOR)
    DOWNLOAD_VIEW_MAX_TEXT_SPACING = int(BASE_DOWNLOAD_VIEW_MAX_TEXT_SPACING * SCALE_FACTOR)

    # Navigation constants
    VISIBLE_DOWNLOADS = 5
    MAX_CONCURRENT_DOWNLOADS = 4
    CARDS_PER_ROW = 3
    CARDS_PER_PAGE = 9  # 3x3 grid
    GAMES_PER_PAGE = 10
    
    # Scroll bar settings (scaled)
    BASE_SCROLL_BAR_WIDTH = 12
    # BASE_SCROLL_BAR_HEIGHT = SCREEN_HEIGHT - 200
    BASE_SCROLL_BAR_HEIGHT = VISIBLE_DOWNLOADS * (BASE_DOWNLOAD_VIEW_ITEM_HEIGHT + DOWNLOAD_VIEW_SPACING) - DOWNLOAD_VIEW_SPACING
    BASE_SCROLL_BAR_X_OFFSET = 20
    BASE_SCROLL_BAR_Y_OFFSET = BASE_DOWNLOAD_VIEW_START_Y
    BASE_SCROLL_BAR_MIN_THUMB_HEIGHT = 30
    
    SCROLL_BAR_WIDTH = int(BASE_SCROLL_BAR_WIDTH * SCALE_FACTOR)
    SCROLL_BAR_HEIGHT = int(BASE_SCROLL_BAR_HEIGHT * SCALE_FACTOR)
    SCROLL_BAR_X_OFFSET = int(BASE_SCROLL_BAR_X_OFFSET * SCALE_FACTOR)
    SCROLL_BAR_Y_OFFSET = int(BASE_SCROLL_BAR_Y_OFFSET * SCALE_FACTOR)
    SCROLL_BAR_MIN_THUMB_HEIGHT = int(BASE_SCROLL_BAR_MIN_THUMB_HEIGHT * SCALE_FACTOR)
    # Resource paths
    FONT_SIZE = 16
    
    # Animation timings
    LOADING_ANIMATION_SPEED = 100  # milliseconds per frame
    IMAGE_LOAD_DELAY = 500  # milliseconds to wait before loading new image
    
    # Network settings
    DOWNLOAD_CHUNK_SIZE = 8192
    TIMEOUT = 10  # seconds
    
    # UI constants
    MAX_TITLE_LENGTH = 50
    PROGRESS_BAR_HEIGHT = 20
    CARD_WIDTH = 200
    CARD_HEIGHT = 150
    CARD_MARGIN = 20

    # Compact layout: used on 4:3 and squarer screens (e.g. the 640x480 panels of
    # the Anbernic RG35XX / RG40XX family). The default layout is designed for a
    # 1280x720 canvas and wastes most of a 4:3 screen, so these devices get a
    # layout that is designed for a 960x720 canvas and sized from the real screen.
    COMPACT_ASPECT_THRESHOLD = 1.5
    COMPACT_BASE_SCREEN_WIDTH = 960
    COMPACT_LAYOUT = False
    MARGIN = 0               # Compact only: outer margin
    HEADER_TEXT_Y = 0        # Compact only: top of the header text row
    HEADER_GLYPH_HEIGHT = 0  # Compact only: height of the L/R glyphs in the header
    CONTENT_TOP = 0          # Compact only: first row below the header
    CONTENT_BOTTOM = 0       # Compact only: first row of the footer

    @classmethod
    def update_screen_size(cls, width, height):
        """Update screen size and recalculate all scaled dimensions"""
        cls.SCREEN_WIDTH = width
        cls.SCREEN_HEIGHT = height
        cls.COMPACT_LAYOUT = (width / height) < cls.COMPACT_ASPECT_THRESHOLD
        base_width = cls.COMPACT_BASE_SCREEN_WIDTH if cls.COMPACT_LAYOUT else cls.BASE_SCREEN_WIDTH
        cls.SCALE_X = width / base_width
        cls.SCALE_Y = height / cls.BASE_SCREEN_HEIGHT
        cls.SCALE_FACTOR = min(cls.SCALE_X, cls.SCALE_Y)
        
        # Update all scaled dimensions
        for attr_name in dir(cls):
            if attr_name.startswith('BASE_'):
                scaled_attr_name = attr_name[5:]  # Remove 'BASE_' prefix
                # The real screen size must never be replaced by a scaled copy of
                # the reference size: on a non-16:9 screen that shrinks the height
                # the views lay out against (640x480 was treated as 640x360).
                if scaled_attr_name in ('SCREEN_WIDTH', 'SCREEN_HEIGHT'):
                    continue
                if hasattr(cls, scaled_attr_name):
                    base_value = getattr(cls, attr_name)
                    if isinstance(base_value, (int, float)):
                        setattr(cls, scaled_attr_name, int(base_value * cls.SCALE_FACTOR))

        if cls.COMPACT_LAYOUT:
            cls._apply_compact_layout()

    @classmethod
    def _apply_compact_layout(cls):
        """Size the layout from the real screen instead of the 16:9 reference."""
        def px(value):
            return max(1, int(round(value * cls.SCALE_FACTOR)))

        cls.MARGIN = px(24)
        cls.HEADER_TEXT_Y = px(14)
        cls.HEADER_GLYPH_HEIGHT = px(27)
        cls.CONTENT_TOP = px(60)
        cls.CONTENT_BOTTOM = cls.SCREEN_HEIGHT - px(60)
        content_width = cls.SCREEN_WIDTH - cls.MARGIN * 2
        content_height = cls.CONTENT_BOTTOM - cls.CONTENT_TOP

        # Button hints: CONTROL_SIZE is the glyph height, the row sits in the footer
        cls.CONTROL_SIZE = px(30)
        cls.CONTROL_SPACING = px(18)
        cls.CONTROL_MARGIN = cls.MARGIN
        cls.CONTROL_BOTTOM_MARGIN = px(45)

        # Platform / source grid fills the content area
        rows = cls.CARDS_PER_PAGE // cls.CARDS_PER_ROW
        cls.GRID_SPACING = px(12)
        cls.CARD_WIDTH = (content_width - cls.GRID_SPACING * (cls.CARDS_PER_ROW - 1)) // cls.CARDS_PER_ROW
        cls.CARD_HEIGHT = (content_height - cls.GRID_SPACING * (rows - 1)) // rows
        cls.CARD_IMAGE_HEIGHT = cls.CARD_HEIGHT - px(34)

        # Games list on the left, cover art on the right
        cls.GAME_LIST_START_Y = cls.CONTENT_TOP
        cls.GAME_LIST_SPACING = px(8)
        cls.GAME_LIST_ITEM_HEIGHT = (content_height - cls.GAME_LIST_SPACING * (cls.GAMES_PER_PAGE - 1)) // cls.GAMES_PER_PAGE
        cls.GAME_LIST_SPACING_BETWEEN = px(20)
        cls.GAME_LIST_CARD_PADDING = px(10)
        # Cover card: 40% of the width, leaving room for two info lines above
        # it and one line below it
        cover_card = min(int(content_width * 0.4), content_height - px(32) * 3)
        cls.GAME_LIST_IMAGE_SIZE = cover_card - cls.GAME_LIST_CARD_PADDING * 2
        cls.GAME_LIST_WIDTH = content_width - cover_card - cls.GAME_LIST_SPACING_BETWEEN

        # Download list fills the content area
        cls.DOWNLOAD_VIEW_START_Y = cls.CONTENT_TOP
        cls.DOWNLOAD_VIEW_SPACING = px(10)
        cls.DOWNLOAD_VIEW_ITEM_HEIGHT = (content_height - cls.DOWNLOAD_VIEW_SPACING * (cls.VISIBLE_DOWNLOADS - 1)) // cls.VISIBLE_DOWNLOADS
        cls.DOWNLOAD_VIEW_SIDE_PADDING = cls.MARGIN
        cls.DOWNLOAD_VIEW_INNER_PADDING = px(14)
        cls.DOWNLOAD_VIEW_TEXT_PADDING = cls.MARGIN + px(14)
        cls.DOWNLOAD_VIEW_TEXT_START_X = cls.MARGIN + px(14)
        cls.DOWNLOAD_VIEW_TEXT_Y_OFFSET = px(46)
        cls.DOWNLOAD_VIEW_TEXT_SPACING = px(20)
        cls.DOWNLOAD_VIEW_PROGRESS_BAR_HEIGHT = px(12)

        # Dialogs can use most of the width, which leaves more room for game names
        cls.DIALOG_WIDTH = min(content_width, px(780))

    @classmethod
    def get_font_path(cls):
        """Find a suitable font file"""
        font_files = [
            os.path.join(cls.FONTS_DIR, cls.FONT_NAME),
            # Add more fallback fonts if needed
        ]
        
        for font_path in font_files:
            if os.path.exists(font_path):
                return font_path
        
        return None 