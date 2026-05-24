from typing import Tuple

from actions.app_launcher import open_app
from actions.automation_actions import (
    browser_close_tab,
    browser_go_back,
    browser_go_forward,
    browser_new_tab,
    browser_next_tab,
    browser_previous_tab,
    browser_refresh,
    global_next_track,
    global_play_pause,
    global_previous_track,
    page_scroll_down,
    page_scroll_up,
    page_zoom_in,
    page_zoom_out,
    page_zoom_reset,
    press_enter,
    type_text,
    window_close,
    window_maximize,
    window_minimize,
    window_switch,
)
from actions.browser_actions import (
    browser_find_text,
    browser_focus_address_bar,
    browser_open_bookmark_manager,
    browser_open_bookmarks,
    browser_open_devtools,
    browser_open_downloads,
    browser_open_history,
    browser_open_incognito,
    browser_open_url,
    browser_print_page,
    browser_save_page,
    browser_search,
    browser_view_source,
    open_browser,
    open_site,
    play_on_youtube,
    search_google,
    search_youtube,
    youtube_forward_10s,
    youtube_next_video,
    youtube_pause,
    youtube_play_pause,
    youtube_previous_video,
    youtube_resume,
    youtube_rewind_10s,
    youtube_toggle_captions,
    youtube_toggle_fullscreen,
    youtube_toggle_mute,
    youtube_volume_down,
    youtube_volume_up,
)
from actions.file_actions import create_folder_named, open_desktop, open_documents, open_downloads
from actions.file_actions import (
    delete_path_safe,
    explorer_copy,
    explorer_cut,
    explorer_delete_selected,
    explorer_delete_selected_permanent,
    explorer_focus_address_bar,
    explorer_go_back,
    explorer_go_forward,
    explorer_go_up,
    explorer_new_folder,
    explorer_open_network,
    explorer_open_quick_access,
    explorer_open_recycle_bin,
    explorer_open_this_pc,
    explorer_paste,
    explorer_properties,
    explorer_rename_selected,
    explorer_search,
    explorer_select_all,
    open_path,
)
from actions.system_actions import (
    decrease_volume,
    increase_volume,
    lock_laptop,
    mute_volume,
    restart_laptop,
    shutdown_laptop,
    take_screenshot,
)
from ai.gemini_brain import GeminiBrain
from core.safety import SafetyGuard
from database.supabase_client import SupabaseService


class CommandRouter:
    def __init__(self, db: SupabaseService, ai_brain: GeminiBrain, safety: SafetyGuard) -> None:
        self.db = db
        self.ai_brain = ai_brain
        self.safety = safety
        self.pending_delete_path: str | None = None

    def route(self, command: str) -> Tuple[str, str]:
        cmd = command.lower().strip()

        maybe_confirmed = self.safety.validate_confirmation(cmd)
        if maybe_confirmed == "shutdown":
            response = shutdown_laptop()
            return response, "system"
        if maybe_confirmed == "restart":
            response = restart_laptop()
            return response, "system"
        if maybe_confirmed == "delete path" and self.pending_delete_path:
            response = delete_path_safe(self.pending_delete_path)
            self.pending_delete_path = None
            return response, "file-danger"
        if maybe_confirmed == "Confirmation timed out.":
            self.pending_delete_path = None
            return "Confirmation timed out. Please repeat the command.", "safety"

        if cmd in ["open chrome", "open edge", "open vscode", "open visual studio code", "open notepad", "open calculator", "open spotify", "open browser"]:
            if cmd == "open browser":
                return open_browser(), "browser-control"
            key = cmd.replace("open ", "").replace("visual studio code", "vscode")
            return open_app(key), "app"
        if cmd == "open file explorer":
            return open_app("file explorer"), "app"
        if cmd == "open command prompt":
            return open_app("command prompt"), "app"
        if cmd == "open settings":
            return open_app("settings"), "app"

        if cmd in ["open youtube", "open google", "open github", "open linkedin", "open myupscmentor", "open myupscmentor.life"]:
            site = cmd.replace("open ", "")
            return open_site(site), "web"

        if cmd.startswith("open ") and "." in cmd:
            site = cmd.replace("open ", "", 1)
            return open_site(site), "web"

        if cmd.startswith("search google for "):
            query = command[len("search google for "):].strip()
            return search_google(query), "web"
        if cmd.startswith("search browser for "):
            query = command[len("search browser for "):].strip()
            return browser_search(query), "browser-control"
        if cmd.startswith("find on page "):
            text = command[len("find on page "):].strip()
            return browser_find_text(text), "browser-control"
        if cmd.startswith("go to "):
            site = command[len("go to "):].strip()
            return browser_open_url(site), "browser-control"
        if cmd.startswith("search youtube for "):
            query = command[len("search youtube for "):].strip()
            return search_youtube(query), "web"
        if cmd.startswith("play ") and " on youtube" in cmd:
            song = command.lower().replace("play ", "", 1).rsplit(" on youtube", 1)[0].strip()
            return play_on_youtube(song), "web"
        if cmd.startswith("play song "):
            song = command[len("play song "):].strip()
            return play_on_youtube(song), "web"
        if cmd.startswith("play youtube "):
            song = command[len("play youtube "):].strip()
            return play_on_youtube(song), "web"
        if cmd == "youtube pause":
            return youtube_pause(), "web-control"
        if cmd == "youtube resume":
            return youtube_resume(), "web-control"
        if cmd in ["youtube play pause", "youtube toggle play"]:
            return youtube_play_pause(), "web-control"
        if cmd in ["youtube next", "youtube next video"]:
            return youtube_next_video(), "web-control"
        if cmd in ["youtube previous", "youtube previous video"]:
            return youtube_previous_video(), "web-control"
        if cmd in ["youtube forward", "youtube skip"]:
            return youtube_forward_10s(), "web-control"
        if cmd in ["youtube rewind", "youtube back"]:
            return youtube_rewind_10s(), "web-control"
        if cmd == "youtube mute":
            return youtube_toggle_mute(), "web-control"
        if cmd == "youtube volume up":
            return youtube_volume_up(), "web-control"
        if cmd == "youtube volume down":
            return youtube_volume_down(), "web-control"
        if cmd == "youtube fullscreen":
            return youtube_toggle_fullscreen(), "web-control"
        if cmd in ["youtube captions", "youtube subtitles"]:
            return youtube_toggle_captions(), "web-control"

        if cmd == "take screenshot":
            return take_screenshot(), "system"
        if cmd == "increase volume":
            return increase_volume(), "system"
        if cmd == "decrease volume":
            return decrease_volume(), "system"
        if cmd == "mute volume":
            return mute_volume(), "system"
        if cmd == "lock laptop":
            return lock_laptop(), "system"
        if cmd == "shutdown laptop":
            return self.safety.request_confirmation("shutdown"), "safety"
        if cmd == "restart laptop":
            return self.safety.request_confirmation("restart"), "safety"

        if cmd.startswith("create folder named "):
            folder = command[len("create folder named "):].strip()
            return create_folder_named(folder), "file"
        if cmd.startswith("open folder "):
            target = command[len("open folder "):].strip()
            return open_path(target), "file"
        if cmd.startswith("open path "):
            target = command[len("open path "):].strip()
            return open_path(target), "file"
        if cmd == "open desktop":
            return open_desktop(), "file"
        if cmd == "open downloads":
            return open_downloads(), "file"
        if cmd == "open documents":
            return open_documents(), "file"
        if cmd in ["explorer new folder", "new folder in explorer"]:
            return explorer_new_folder(), "file-explorer"
        if cmd in ["explorer rename", "rename selected file"]:
            return explorer_rename_selected(), "file-explorer"
        if cmd in ["explorer delete selected", "delete selected file"]:
            return explorer_delete_selected(), "file-explorer"
        if cmd in ["explorer permanent delete", "permanently delete selected"]:
            return explorer_delete_selected_permanent(), "file-explorer"
        if cmd in ["explorer copy", "copy selected file"]:
            return explorer_copy(), "file-explorer"
        if cmd in ["explorer cut", "cut selected file"]:
            return explorer_cut(), "file-explorer"
        if cmd in ["explorer paste", "paste file here"]:
            return explorer_paste(), "file-explorer"
        if cmd in ["explorer select all", "select all files"]:
            return explorer_select_all(), "file-explorer"
        if cmd in ["explorer properties", "file properties"]:
            return explorer_properties(), "file-explorer"
        if cmd in ["explorer back", "file explorer back"]:
            return explorer_go_back(), "file-explorer"
        if cmd in ["explorer forward", "file explorer forward"]:
            return explorer_go_forward(), "file-explorer"
        if cmd in ["explorer up", "go to parent folder"]:
            return explorer_go_up(), "file-explorer"
        if cmd in ["explorer address bar", "focus address bar"]:
            return explorer_focus_address_bar(), "file-explorer"
        if cmd == "open quick access":
            return explorer_open_quick_access(), "file-explorer"
        if cmd == "open this pc":
            return explorer_open_this_pc(), "file-explorer"
        if cmd == "open recycle bin":
            return explorer_open_recycle_bin(), "file-explorer"
        if cmd == "open network":
            return explorer_open_network(), "file-explorer"
        if cmd.startswith("explorer search "):
            query = command[len("explorer search "):].strip()
            return explorer_search(query), "file-explorer"
        if cmd.startswith("delete path "):
            self.pending_delete_path = command[len("delete path "):].strip()
            return self.safety.request_confirmation("delete path"), "file-danger"

        if cmd.startswith("type "):
            text = command[len("type "):]
            return type_text(text), "automation"
        if cmd in ["press enter", "hit enter"]:
            return press_enter(), "automation"

        if cmd in ["new tab", "open new tab"]:
            return browser_new_tab(), "browser-control"
        if cmd in ["address bar", "focus browser address bar"]:
            return browser_focus_address_bar(), "browser-control"
        if cmd in ["close tab", "close current tab"]:
            return browser_close_tab(), "browser-control"
        if cmd in ["next tab", "switch to next tab"]:
            return browser_next_tab(), "browser-control"
        if cmd in ["previous tab", "switch to previous tab"]:
            return browser_previous_tab(), "browser-control"
        if cmd in ["refresh page", "reload page"]:
            return browser_refresh(), "browser-control"
        if cmd in ["go back", "browser back"]:
            return browser_go_back(), "browser-control"
        if cmd in ["go forward", "browser forward"]:
            return browser_go_forward(), "browser-control"
        if cmd in ["scroll down", "page down"]:
            return page_scroll_down(), "browser-control"
        if cmd in ["scroll up", "page up"]:
            return page_scroll_up(), "browser-control"
        if cmd in ["zoom in", "browser zoom in"]:
            return page_zoom_in(), "browser-control"
        if cmd in ["zoom out", "browser zoom out"]:
            return page_zoom_out(), "browser-control"
        if cmd in ["reset zoom", "normal zoom"]:
            return page_zoom_reset(), "browser-control"
        if cmd in ["open browser history", "browser history"]:
            return browser_open_history(), "browser-control"
        if cmd in ["open browser downloads", "browser downloads"]:
            return browser_open_downloads(), "browser-control"
        if cmd in ["toggle bookmarks bar", "bookmarks bar"]:
            return browser_open_bookmarks(), "browser-control"
        if cmd in ["open bookmark manager", "bookmark manager"]:
            return browser_open_bookmark_manager(), "browser-control"
        if cmd in ["open incognito", "incognito mode"]:
            return browser_open_incognito(), "browser-control"
        if cmd in ["open devtools", "developer tools"]:
            return browser_open_devtools(), "browser-control"
        if cmd in ["view page source", "browser source"]:
            return browser_view_source(), "browser-control"
        if cmd in ["save page", "save this page"]:
            return browser_save_page(), "browser-control"
        if cmd in ["print page", "print this page"]:
            return browser_print_page(), "browser-control"

        if cmd in ["play music", "pause music", "toggle music", "play pause"]:
            return global_play_pause(), "media-control"
        if cmd in ["next song", "next track"]:
            return global_next_track(), "media-control"
        if cmd in ["previous song", "previous track"]:
            return global_previous_track(), "media-control"

        if cmd in ["minimize window", "minimize app"]:
            return window_minimize(), "window-control"
        if cmd in ["maximize window", "maximize app"]:
            return window_maximize(), "window-control"
        if cmd in ["close window", "close app"]:
            return window_close(), "window-control"
        if cmd in ["switch window", "change window"]:
            return window_switch(), "window-control"

        ai_text = self.ai_brain.ask(command)
        self.db.insert_ai_conversation(command, ai_text)
        return ai_text, "ai"
