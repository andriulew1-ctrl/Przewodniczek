import discord
from discord.ext import commands
import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


class PrzewodnikSelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(label="Role", description="Czym są role i gdzie je znaleźć", emoji="👑"),
            discord.SelectOption(label="Ogłoszenia", description="Gdzie trafiają informacje i ankiety", emoji="📢"),
            discord.SelectOption(label="Bezrobotny i Gaduła", description="Tygodniowe role za aktywność", emoji="🏆"),
            discord.SelectOption(label="Tickety", description="Rekrutacja, pomysły i zgłoszenia", emoji="🎫"),
            discord.SelectOption(label="Komendy i bumpy", description="Gdzie używać komend i jak bumpować", emoji="🤖"),
            discord.SelectOption(label="Urodzinki", description="Jak ustawić swoją datę urodzin", emoji="🎂"),
            discord.SelectOption(label="Zarząd", description="Hierarchia administracji serwera", emoji="🛡️"),
            discord.SelectOption(label="VC", description="Zasady korzystania z kanałów głosowych", emoji="🎙️"),
            discord.SelectOption(label="Regulamin", description="Zasady panujące na serwerze", emoji="📜"),
            discord.SelectOption(label="Krótka historia serwera", description="Skąd się wzięło Metro i jego dzieje", emoji="⏳"),
            discord.SelectOption(label="Metrosie i Cwel roku", description="Styczniowe plebiscyty serwerowe", emoji="🎉"),
        ]
        super().__init__(
            placeholder="Wybierz temat z przewodnika...",
            min_values=1,
            max_values=1,
            options=options,
            custom_id="przewodnik_menu_metro",
        )

    async def callback(self, interaction: discord.Interaction):
        wybor = self.values[0]
        embed = discord.Embed(color=discord.Color.green())

        if wybor == "Role":
            embed.title = "👑 Role"
            embed.description = (
                "Role to ikonki przy twoim profilu na serwerze, wiedza z nich pomaga w prowadzeniu rozmowy itd. "
                "Role możesz zaznaczać na kanale Role."
            )

        elif wybor == "Ogłoszenia":
            embed.title = "📢 Ogłoszenia"
            embed.description = (
                "Na kanale Ogłoszenia zamieszczamy informację o życiu serwera i jego aktualizacjach itp. "
                "Za to na Ogłoszeniach członków wrzucamy ankiety, pierdoły i sprawy/pytania które chcieliście byśmy udostępnili."
            )

        elif wybor == "Bezrobotny i Gaduła":
            embed.title = "🏆 Bezrobotny i Gaduła"
            embed.description = (
                "Bezrobotny i gaduła tygodnia to role z kolorami do zdobycia za aktywność.\n\n"
                "• **Bezrobotny** – za top 1 wiadomości w ciągu tygodnia.\n"
                "• **Gaduła** – za top 1 godzin na voice chacie w tygodniu.\n\n"
                "Właścicieli tych ról wybieramy na nowo z każdym tygodniem."
            )

        elif wybor == "Tickety":
            embed.title = "🎫 Tickety"
            embed.description = (
                "Na kanale tickety można wysłać ticketa rekrutacji (jeśli akurat ją ogłosiliśmy) albo wysłać nam informacje "
                "w jakiejś sprawie, np. pomysł, pytania lub problem z innym członkiem serwera.\n\n"
                "**Nie bójcie się niczego zgłaszać!!!**"
            )

        elif wybor == "Komendy i bumpy":
            embed.title = "🤖 Komendy i bumpy"
            embed.description = (
                "Komend możecie u nas używać jedynie na kanale **Komendy** (mamy dużo fajnych), a bumpów na **Bumpy**.\n\n"
                "Bumpy to podbicie serwera, pomaga nam to docierać do nowych osób. Bumpować można komendami `/bump` "
                "od bota Dzik oraz Disboard raz na 3 godziny. Będziemy wdzięczni za wsparcie!"
            )

        elif wybor == "Urodzinki":
            embed.title = "🎂 Urodzinki"
            embed.description = (
                "Na kanale Urodzinki wyświetlają się powiadomienia z waszymi urodzinami.\n\n"
                "Wpisać swoje urodziny możecie przez komendę:\n"
                "`/set-birthday [europe/warsaw] wasza data oraz Yes`"
            )

        elif wybor == "Zarząd":
            embed.title = "🛡️ Zarząd (Administracja)"
            embed.description = (
                "Administracja serwera składa się z (rosnąco pozycją):\n\n"
                "🟩 **Pomocnicy** – okres próbny moda (zielony kolor nicku)\n"
                "🟦 **Modzi** – (niebieski)\n"
                "🩷 **Admini** – (różowy)\n"
                "👑 **Ownerzy** – (złoty) właściciele serwera"
            )

        elif wybor == "VC":
            embed.title = "🎙️ Voice Chat (VC)"
            embed.description = (
                "Wchodząc na voice chat gdy nikogo nie ma, najlepiej oznaczyć ping `@voicechat`. "
                "Jeśli w ciągu 20 min nikt nie przyjdzie, wyjdź z kanału by nie psuć statystyk.\n\n"
                "Nie spamuj również pingiem."
            )

        elif wybor == "Regulamin":
            embed.title = "📜 Regulamin"
            embed.description = (
                "Regulamin jest u nas prosty, krótki i czytelny.\n"
                "Istnieją też niepisane zasady, które stosujemy na logikę, np. zakaz promowania skrajnych ideologii itp."
            )

        elif wybor == "Krótka historia serwera":
            embed.title = "⏳ Krótka historia serwera"
            embed.description = (
                "Serwer został założony **21 sierpnia 2025 r.** przez Szogunka, Kasię, Adę oraz Ghoula. "
                "Ostatniej dwójki już nie ma na serwerze z powodu dram.\n\n"
                "Ada usunęła Metro w czerwcu 2026, ale zostało odbudowane. "
                "Jeśli interesuje cię temat albo szczegóły – sprawdź iceberg (na ogłoszeniach) albo popytaj np. Szogunka."
            )

        elif wybor == "Metrosie i Cwel roku":
            embed.title = "🎉 Metrosie i Cwel roku"
            embed.description = (
                "W styczniu na Metrze mają miejsce dwa plebiscyty:\n\n"
                "🏆 **Metrosie** – odpowiednik złotych Antosii, wybieramy zwycięzcę w jakiejś kategorii np. Ship roku albo shon roku.\n"
                "💀 **Cwel roku** – wybranie największego cwela z danego roku (biorąc pod uwagę dramy itp).\n\n"
                "W obu wydarzeniach wybierają członkowie poprzez ankiety."
            )

        embed.set_footer(text="Wybierz inną kategorię z menu poniżej, aby przełączyć widok.")
        await interaction.response.edit_message(embed=embed, view=self.view)


class PrzewodnikView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(PrzewodnikSelect())


@bot.event
async def on_ready():
    bot.add_view(PrzewodnikView())
    try:
        synced = await bot.tree.sync()
        print(f"Zsynchronizowano {len(synced)} komend slash.")
    except Exception as e:
        print(f"Błąd synchronizacji: {e}")
    print(f"Zalogowano jako {bot.user}!")


@bot.tree.command(name="przewodnik", description="Wyświetla interaktywny przewodnik po serwerze")
async def przewodnik(interaction: discord.Interaction):
    embed = discord.Embed(
        title="📖 Przewodnik po Metrze",
        description="Wybierz interesujący Cię temat z rozwijanego menu poniżej, aby dowiedzieć się więcej o naszym serwerze:",
        color=discord.Color.green(),
    )
    await interaction.response.send_message(embed=embed, view=PrzewodnikView())


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

    def do_HEAD(self):
        self.send_response(200)
        self.end_headers()

    def log_message(self, format, *args):
        pass


def start_http_server():
    port = int(os.getenv("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), HealthHandler)
    server.serve_forever()


threading.Thread(target=start_http_server, daemon=True).start()

TOKEN = os.getenv("DISCORD_TOKEN")
bot.run(TOKEN)
