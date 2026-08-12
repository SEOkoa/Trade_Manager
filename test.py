from textual.app import App, ComposeResult
from textual.containers import Container, Grid, Horizontal, VerticalScroll
from textual.widgets import Button, Footer, Header, Input, Label, Static, TabbedContent, TabPane

class Dashboard(Static):
    def compose(self) -> ComposeResult:
        with Container(id="information", classes="dashboard-grid"):
            with VerticalScroll(classes="dashboard-info"):
                yield Label("대시보드 탭이 선택되었습니다.",classes="dashboard-label")
                yield Label("여기에 대시보드 내용을 추가할 수 있습니다.", classes="dashboard-label")


class Trade_manager_tui(App):
    """Trade Manager TUI"""

    BINDINGS = [("d", "toggle_dark", "Dark mode")]
    CSS_PATH = "grid.tcss" 

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()

        with TabbedContent(initial="dashboard_tab"):
            
            # ────────── [1. 대시보드 탭] ──────────
            with TabPane("대시보드", id="dashboard_tab"):
                yield Dashboard()

            # ────────── [2. 세부내역 탭] ──────────
            with TabPane("세부내역", id="advanced_tab"):
                yield Label("세부내역 탭이 선택되었습니다.")
           
            # ────────── [3. 설정 탭] ──────────
            with TabPane("설정", id="settings_tab"):
                yield Label("설정 탭이 선택되었습니다.")
                

    def on_mount(self) -> None:
        self.title = "Trade Manager"
        self.sub_title = "Alpha v0.1"

    def action_toggle_dark(self) -> None:
        """An action to toggle dark mode."""
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )
        
        yield Footer()

if __name__ == "__main__":
    app = Trade_manager_tui()
    app.run()
