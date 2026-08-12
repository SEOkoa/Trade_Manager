from textual.app import App, ComposeResult
from textual.containers import Container, Grid, Horizontal, VerticalScroll
from textual.widgets import Button, Footer, Header, Input, Label, Static, TabbedContent, TabPane

# 더 이상 Markdown 변수는 사용하지 않고, 순수 컴포넌트로 화면을 구성합니다.

class Trade_manager_tui(App):
    """Trade Manager TUI"""

    BINDINGS = [("d", "toggle_dark", "Dark mode")]
    CSS_PATH = "grid.tcss"  # 이 파일에 전체 화면 디자인을 담습니다.

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield Footer()

        # 전체 화면을 감싸는 탭 시작
        with TabbedContent(initial="dashboard_tab"):
            
            # ────────── [1. 대시보드 탭] ──────────
            with TabPane("대시보드", id="dashboard_tab"):
                print("대시보드 탭이 선택되었습니다.")

            # ────────── [2. 세부내역 탭] ──────────
            with TabPane("세부내역", id="advanced_tab"):
                print("세부내역 탭이 선택되었습니다.")
           
            # ────────── [3. 설정 탭] ──────────
            with TabPane("설정", id="settings_tab"):
                print("설정 탭이 선택되었습니다.")
                

    def on_mount(self) -> None:
        self.title = "Trade Manager"
        self.sub_title = "Alpha v0.1"

    def action_toggle_dark(self) -> None:
        """An action to toggle dark mode."""
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )


if __name__ == "__main__":
    app = Trade_manager_tui()
    app.run()
