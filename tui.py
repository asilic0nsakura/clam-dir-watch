import npyscreen
import scanner.py


class App(npyscreen.NPSAppManaged):
    def onStart(self):
        self.addForm("MAIN", MainForm, name="ClamAV Scanner")


class MainForm(npyscreen.Form):
    def create(self):
        self.add(npyscreen.TitleText, name="Config File:", value="config.json")
        self.add(npyscreen.ButtonPress, name="Scan", when_pressed_function=self.scan)

    def scan(self):
        config_file = self.get_widget("Config File:").value
        scanner.scan(config_file)


if __name__ == "__main__":
    App().run()
