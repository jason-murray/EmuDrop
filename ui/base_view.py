"""
Base view class that provides common functionality for all views.
"""
from typing import Dict, List, Optional, Tuple
import sdl2
import math
import time
import os
import ctypes
from utils.theme import Theme
from utils.config import Config
from utils.logger import logger

class BaseView:
    """Base class for all views in the application"""

    # Compact layout button hints: image -> (glyph x, glyph width, label).
    # The hint images contain a button glyph followed by a caption baked in at
    # inconsistent sizes. The compact layout crops the glyph out (x and width
    # are in source pixels) and draws the caption with the app font instead.
    CONTROL_HINTS = {
        "back.png": (0, 292, "Back"),
        "downloads.png": (0, 292, "Downloads"),
        "grid-controls.png": (0, 83, "Move"),
        "list-controls.png": (0, 83, "Move"),
        "next-page.png": (4, 770, "Next"),
        "pause-resume.png": (0, 375, "Pause/Resume"),
        "previous-page.png": (0, 795, "Prev"),
        "search.png": (0, 292, "Search"),
        "select.png": (0, 292, "Select"),
        "sources.png": (0, 375, "Sources"),
    }
    # The slanted L/R glyphs overlap their caption horizontally, so the caption
    # is blanked out before cropping: image -> (left, top, right, bottom)
    CONTROL_HINT_ERASE = {
        "previous-page.png": (772, 70, 1000, 230),
        "next-page.png": (745, 85, 1000, 215),
    }
    # In the compact layout these two are drawn next to the page counter
    PAGING_HINTS = ("previous-page.png", "next-page.png")
    # Pre-scaled glyph textures shared by all views: (image, height) -> (texture, w, h)
    _glyph_cache = {}

    def __init__(self, renderer, font=None):
        """Initialize the base view with common components"""
        self.renderer = renderer
        self.font = font if font else self._load_font()
        self.texture_manager = None
        
    def set_texture_manager(self, texture_manager):
        """Set the texture manager instance"""
        self.texture_manager = texture_manager
    
    def get_texture(self, image_path: str) -> Optional[sdl2.SDL_Texture]:
        """Get a texture using the texture manager"""
        if self.texture_manager:
            return self.texture_manager.get_texture(image_path)
        return None
    
    def _load_font(self):
        """Load the font with the correct scaled size"""
        font_path = Config.get_font_path()
        if font_path:
            try:
                font = sdl2.sdlttf.TTF_OpenFont(font_path.encode('utf-8'), Config.FONT_SIZE)
                if font:
                    logger.info(f"Font loaded successfully: {font_path}")
                    return font
            except Exception as e:
                logger.error(f"Failed to load font: {e}")
        return None
        
    def render_title(self, title: str) -> None:
        """Render a title at the top of the view"""
        self.render_text(
            title,
            Config.SCREEN_WIDTH // 2,
            Config.HEADER_TEXT_Y if Config.COMPACT_LAYOUT else int(40 * Config.SCALE_FACTOR),  # Scale the position
            color=Theme.TEXT_PRIMARY,
            center=True
        )
        
    def render_background(self, simplified=False) -> None:
        """Render a modern gradient background with subtle animation"""
        try:
            if simplified:
                sdl2.SDL_SetRenderDrawColor(self.renderer, *Theme.BG_DARK, 255)
                bg_rect = sdl2.SDL_Rect(0, 0, Config.SCREEN_WIDTH, Config.SCREEN_HEIGHT)
                sdl2.SDL_RenderFillRect(self.renderer, bg_rect)
                return
                
            current_time = time.time()
            animation = (math.sin(current_time) + 1) * 0.5
            
            for y in range(Config.SCREEN_HEIGHT):
                progress = y / Config.SCREEN_HEIGHT
                base_r = int(Theme.BG_DARKER[0] + (Theme.BG_DARK[0] - Theme.BG_DARKER[0]) * progress)
                base_g = int(Theme.BG_DARKER[1] + (Theme.BG_DARK[1] - Theme.BG_DARKER[1]) * progress)
                base_b = int(Theme.BG_DARKER[2] + (Theme.BG_DARK[2] - Theme.BG_DARKER[2]) * progress)
                
                r = int(base_r + animation * 10)
                g = int(base_g + animation * 10)
                b = int(base_b + animation * 10)
                
                sdl2.SDL_SetRenderDrawColor(self.renderer, r, g, b, 255)
                line = sdl2.SDL_Rect(0, y, Config.SCREEN_WIDTH, 1)
                sdl2.SDL_RenderFillRect(self.renderer, line)

        except Exception as e:
            logger.error(f"Error rendering background: {e}", exc_info=True)
            
    def render_card(self, x: int, y: int, width: int, height: int, 
                   selected: bool = False, hovered: bool = False) -> None:
        """Render a modern card with shadow and hover effects"""
        try:
            # Scale shadow offset
            shadow_offset = int(4 * Config.SCALE_FACTOR)
            
            # Draw shadow
            shadow_rect = sdl2.SDL_Rect(
                int(x + shadow_offset),
                int(y + shadow_offset),
                int(width),
                int(height)
            )
            sdl2.SDL_SetRenderDrawBlendMode(self.renderer, sdl2.SDL_BLENDMODE_BLEND)
            sdl2.SDL_SetRenderDrawColor(self.renderer, *Theme.SHADOW_COLOR)
            sdl2.SDL_RenderFillRect(self.renderer, shadow_rect)
            
            # Draw card background
            bg_color = Theme.CARD_SELECTED if selected else Theme.CARD_BG
            if hovered:
                bg_color = Theme.get_hover_color(bg_color)
            
            card_rect = sdl2.SDL_Rect(int(x), int(y), int(width), int(height))
            sdl2.SDL_SetRenderDrawColor(self.renderer, *bg_color, 255)
            sdl2.SDL_RenderFillRect(self.renderer, card_rect)
            
            # Draw border
            sdl2.SDL_SetRenderDrawColor(self.renderer, *Theme.CARD_BORDER, 255)
            sdl2.SDL_RenderDrawRect(self.renderer, card_rect)
            
            # Draw glow effect for selected cards
            if selected:
                glow_size = int(2 * Config.SCALE_FACTOR)
                sdl2.SDL_SetRenderDrawBlendMode(self.renderer, sdl2.SDL_BLENDMODE_BLEND)
                sdl2.SDL_SetRenderDrawColor(self.renderer, *Theme.GLOW_COLOR)
                glow_rect = sdl2.SDL_Rect(
                    int(x - glow_size),
                    int(y - glow_size),
                    int(width + glow_size * 2),
                    int(height + glow_size * 2)
                )
                sdl2.SDL_RenderFillRect(self.renderer, glow_rect)

        except Exception as e:
            logger.error(f"Error rendering card: {e}", exc_info=True)
            
    def create_text_texture(self, text: str, color: tuple = Theme.TEXT_PRIMARY) -> Tuple[Optional[sdl2.SDL_Texture], int, int]:
        """Create a texture from text using the texture manager"""
        try:
            text_color = sdl2.SDL_Color(*color)
            surface = sdl2.sdlttf.TTF_RenderText_Blended(self.font, text.encode(), text_color)
            if surface and self.texture_manager:
                texture = sdl2.SDL_CreateTextureFromSurface(self.renderer, surface)
                width = surface.contents.w
                height = surface.contents.h
                sdl2.SDL_FreeSurface(surface)
                return texture, width, height
        except Exception as e:
            logger.error(f"Error creating text texture: {e}", exc_info=True)
        return None, 0, 0

    def render_text(self, text: str, x: int, y: int, 
                   color: tuple = Theme.TEXT_PRIMARY, 
                   center: bool = False) -> None:
        """Render text at the specified position"""
        try:
            texture, width, height = self.create_text_texture(text, color)
            if texture:
                if center:
                    x -= width // 2
                rect = sdl2.SDL_Rect(int(x), int(y), width, height)
                sdl2.SDL_RenderCopy(self.renderer, texture, None, rect)
                sdl2.SDL_DestroyTexture(texture)
        except Exception as e:
            logger.error(f"Error rendering text: {e}", exc_info=True)
            
    def text_size(self, text: str) -> Tuple[int, int]:
        """Get the rendered width and height of a text without rendering it"""
        width = ctypes.c_int()
        height = ctypes.c_int()
        sdl2.sdlttf.TTF_SizeText(self.font, text.encode(), ctypes.byref(width), ctypes.byref(height))
        return width.value, height.value

    def fit_text(self, text: str, max_width: int) -> str:
        """Shorten a text with an ellipsis so that it fits into max_width"""
        if not text or self.text_size(text)[0] <= max_width:
            return text
        low, high = 0, len(text)
        while low < high:
            middle = (low + high + 1) // 2
            if self.text_size(text[:middle].rstrip() + "...")[0] <= max_width:
                low = middle
            else:
                high = middle - 1
        return text[:low].rstrip() + "..."

    def _render_texture_fitted(self, texture, x: int, y: int, width: int, height: int) -> None:
        """Render a texture centered inside a box, keeping its aspect ratio"""
        texture_width, texture_height = self._get_texture_dimensions(texture)
        if texture_width <= 0 or texture_height <= 0:
            return
        scale = min(width / texture_width, height / texture_height)
        render_width = max(1, int(texture_width * scale))
        render_height = max(1, int(texture_height * scale))
        rect = sdl2.SDL_Rect(
            int(x + (width - render_width) // 2),
            int(y + (height - render_height) // 2),
            render_width,
            render_height
        )
        sdl2.SDL_RenderCopy(self.renderer, texture, None, rect)

    def _get_glyph(self, image_name: str, height: int) -> Tuple[Optional[sdl2.SDL_Texture], int, int]:
        """Get the button glyph of a control hint image, scaled to the given height.

        The source images are far larger than they are shown, so they are
        resampled once with a proper filter instead of letting the renderer
        point-sample them on every frame.
        """
        key = (image_name, height)
        if key in BaseView._glyph_cache:
            return BaseView._glyph_cache[key]

        glyph = (None, 0, 0)
        try:
            from PIL import Image
            glyph_x, glyph_width, _ = self.CONTROL_HINTS[image_name]
            with Image.open(os.path.join(Config.IMAGES_CONTROLS_DIR, image_name)) as image:
                image = image.convert("RGBA")
                if image_name in self.CONTROL_HINT_ERASE:
                    image.paste((0, 0, 0, 0), self.CONTROL_HINT_ERASE[image_name])
                image = image.crop((glyph_x, 0, min(image.width, glyph_x + glyph_width), image.height))
                width = max(1, round(image.width * height / image.height))
                image = image.resize((width, height), Image.LANCZOS)
                pixels = image.tobytes()
            surface = sdl2.SDL_CreateRGBSurfaceWithFormatFrom(
                pixels, width, height, 32, width * 4, sdl2.SDL_PIXELFORMAT_RGBA32
            )
            if surface:
                texture = sdl2.SDL_CreateTextureFromSurface(self.renderer, surface)
                sdl2.SDL_FreeSurface(surface)
                if texture:
                    glyph = (texture, width, height)
        except Exception as e:
            logger.error(f"Error creating control glyph {image_name}: {e}", exc_info=True)

        BaseView._glyph_cache[key] = glyph
        return glyph

    def _render_glyph(self, image_name: str, x: int, y: int, height: int) -> int:
        """Render a button glyph and return its width"""
        texture, width, glyph_height = self._get_glyph(image_name, height)
        if texture:
            sdl2.SDL_RenderCopy(self.renderer, texture, None, sdl2.SDL_Rect(int(x), int(y), width, glyph_height))
        return width

    def _render_compact_page_navigation(self, current_page: int, total_pages: int) -> None:
        """Render the page counter in the header, between the L and R glyphs"""
        height = Config.HEADER_GLYPH_HEIGHT
        gap = max(2, height // 3)
        glyph_widths = sum(self._get_glyph(name, height)[1] for name in self.PAGING_HINTS)

        # Keep clear of the centered title; fall back to a short form if needed
        max_width = Config.SCREEN_WIDTH // 2 - int(80 * Config.SCALE_FACTOR) - Config.MARGIN
        page_text = f"Page {current_page + 1} of {total_pages}"
        if glyph_widths + gap * 2 + self.text_size(page_text)[0] > max_width:
            page_text = f"{current_page + 1}/{total_pages}"
        text_width, text_height = self.text_size(page_text)

        x = Config.MARGIN
        y = Config.HEADER_TEXT_Y
        glyph_y = y + (text_height - height) // 2
        x += self._render_glyph(self.PAGING_HINTS[0], x, glyph_y, height) + gap
        self.render_text(page_text, x, y, color=Theme.TEXT_SECONDARY)
        x += text_width + gap
        self._render_glyph(self.PAGING_HINTS[1], x, glyph_y, height)

    def _render_compact_control_guides(self, controls: Dict[str, List[str]]) -> None:
        """Render button hints as a glyph plus caption, sized to stay readable"""
        height = Config.CONTROL_SIZE
        caption_gap = max(2, height // 5)
        y = Config.SCREEN_HEIGHT - Config.CONTROL_BOTTOM_MARGIN

        def measure(image_name):
            _, glyph_width, _ = self._get_glyph(image_name, height)
            return glyph_width + caption_gap + self.text_size(self.CONTROL_HINTS[image_name][2])[0]

        groups = {}
        for side in ('left', 'right'):
            names = [name for name in controls.get(side, [])
                     if name in self.CONTROL_HINTS and name not in self.PAGING_HINTS]
            groups[side] = [(name, measure(name)) for name in names]

        # Tighten the spacing if the hints would not fit on one row
        spacing = Config.CONTROL_SPACING
        gaps = sum(max(0, len(group) - 1) for group in groups.values()) + (1 if all(groups.values()) else 0)
        hints_width = sum(width for group in groups.values() for _, width in group)
        available = Config.SCREEN_WIDTH - Config.CONTROL_MARGIN * 2
        if gaps and hints_width + spacing * gaps > available:
            spacing = max(2, (available - hints_width) // gaps)

        def draw(image_name, x):
            caption = self.CONTROL_HINTS[image_name][2]
            glyph_width = self._render_glyph(image_name, x, y, height)
            text_height = self.text_size(caption)[1]
            self.render_text(caption, x + glyph_width + caption_gap, y + (height - text_height) // 2,
                             color=Theme.TEXT_SECONDARY)

        x = Config.CONTROL_MARGIN
        for image_name, width in groups['left']:
            draw(image_name, x)
            x += width + spacing

        x = Config.SCREEN_WIDTH - Config.CONTROL_MARGIN
        for image_name, width in reversed(groups['right']):
            x -= width
            draw(image_name, x)
            x -= spacing

    def _render_page_navigation(self, current_page: int, total_pages: int, search_text_result: int=None) -> None:
        """Render page navigation controls"""
        if Config.COMPACT_LAYOUT:
            # The footer is needed for the button hints, so the counter lives
            # in the header. Views place the search result line themselves.
            self._render_compact_page_navigation(current_page, total_pages)
            return

        page_text = f"Page {current_page + 1} of {total_pages}"
        self.render_text(
            page_text,
            Config.SCREEN_WIDTH // 2,
            Config.SCREEN_HEIGHT - int(40 * Config.SCALE_FACTOR),
            color=Theme.TEXT_SECONDARY,
            center=True
        )
        if search_text_result:
            self.render_text(
                search_text_result,
                Config.SCREEN_WIDTH // 2,
                Config.SCREEN_HEIGHT - int(70 * Config.SCALE_FACTOR),
                color=Theme.TEXT_ACCENT,
                center=True
            )

    def _get_texture_dimensions(self, texture) -> Tuple[int, int]:
        """Get the width and height of a texture"""
        w = ctypes.c_int()
        h = ctypes.c_int()
        sdl2.SDL_QueryTexture(texture, None, None, ctypes.byref(w), ctypes.byref(h))
        return w.value, h.value

    def _calculate_render_dimensions(self, width: int, height: int) -> Tuple[int, int, int]:
        """Calculate render dimensions and vertical offset while maintaining aspect ratio"""
        aspect_ratio = width / height
        if aspect_ratio > 1:  # Wider than tall
            render_width = Config.CONTROL_SIZE
            render_height = int(Config.CONTROL_SIZE / aspect_ratio)
            y_offset = (Config.CONTROL_SIZE - render_height) // 2
        else:  # Taller than wide
            render_height = Config.CONTROL_SIZE
            render_width = int(Config.CONTROL_SIZE * aspect_ratio)
            y_offset = 0
        return render_width, render_height, y_offset

    def _render_control_image(self, image_name: str, x: int, y: int) -> None:
        """Render a single control image at the specified position"""
        try:
            image_path = os.path.join(Config.IMAGES_CONTROLS_DIR, image_name)
            texture = self.get_texture(image_path)
            if texture:
                width, height = self._get_texture_dimensions(texture)
                render_width, render_height, y_offset = self._calculate_render_dimensions(width, height)
                
                rect = sdl2.SDL_Rect(
                    int(x),
                    int(y + y_offset),
                    render_width,
                    render_height
                )
                sdl2.SDL_RenderCopy(self.renderer, texture, None, rect)
        except Exception as e:
            logger.error(f"Error rendering control image: {e}", exc_info=True)
            
    def render_control_guides(self, controls: Dict[str, List[str]]) -> None:
        """Render control guides at the bottom of the screen"""
        try:
            if Config.COMPACT_LAYOUT:
                self._render_compact_control_guides(controls)
                return

            # Calculate scaled positions
            bottom_y = Config.SCREEN_HEIGHT - Config.CONTROL_BOTTOM_MARGIN
            left_x = Config.CONTROL_MARGIN
            right_x = Config.SCREEN_WIDTH - Config.CONTROL_MARGIN
            
            # Render left controls
            for i, image_name in enumerate(controls.get('left', [])):
                x = left_x + (Config.CONTROL_SPACING * i)
                self._render_control_image(image_name, x, bottom_y)
            
            # Render right controls from right to left
            for i, image_name in enumerate(reversed(controls.get('right', []))):
                x = right_x - (Config.CONTROL_SPACING * i) - Config.CONTROL_SIZE
                self._render_control_image(image_name, x, bottom_y)
                
        except Exception as e:
            logger.error(f"Error rendering control guides: {e}", exc_info=True)
            
    def _render_active_download_count(self, count):
        """Render the active download count"""
        download_text = f"Active Downloads: {count}"
        text_surface = sdl2.sdlttf.TTF_RenderText_Blended(
            self.font,
            download_text.encode('utf-8'),
            sdl2.SDL_Color(*Theme.TEXT_HIGHLIGHT)
        )
        text_width = text_surface.contents.w
        sdl2.SDL_FreeSurface(text_surface)
        
        if Config.COMPACT_LAYOUT:
            # Same row as the title and the page counter
            x_pos = Config.SCREEN_WIDTH - text_width - Config.MARGIN
            y_pos = Config.HEADER_TEXT_Y
        else:
            x_pos = Config.SCREEN_WIDTH - text_width - int(20 * Config.SCALE_FACTOR)
            y_pos = int(20 * Config.SCALE_FACTOR)
        self.render_text(
            download_text,
            x_pos,
            y_pos,
            color=Theme.TEXT_HIGHLIGHT,
            center=False
        )