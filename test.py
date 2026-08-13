from textual.app import App, ComposeResult
from textual.containers import Container, Grid, Horizontal, VerticalScroll
from textual.widgets import Button, Footer, Header, Input, Label, Static, TabbedContent, TabPane

class Dashboard(Static):
    def compose(self) -> ComposeResult:
        with Grid():
            with Container(id="info_container") as c1:
                c1.border_title = "info"
                yield Label("현재 모드")
                yield Label("계좌번호")
                yield Label("토큰 연결 등 기타정보")                

            with Container(id="kospi_container") as c2:
                c2.border_title = "KOSPI chart"
                yield Label("코스피 지수 그래프로 그릴 예정")
                yield Label("변동폭을 반영할?까?말?까?")


class Trade_manager_tui(App):
    """Trade Manager TUI"""

    BINDINGS = [("d", "toggle_dark", "Dark mode")]
    CSS_PATH = "grid.tcss" 

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield Footer()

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
        


if __name__ == "__main__":
    app = Trade_manager_tui()
    app.run()
