# Komendy i uprawnienia

## Komendy

| Komenda | Edycja | Od wersji | Opis |
|---|---|---|---|
| `/audit status` | Lite & Pro | `v0.1.0` | Wyświetla wersję pluginu, aktywny tryb, ID węzła i adres dokumentacji. |
| `/audit debug` | Lite & Pro | `v0.1.0` | Zwraca zrzut diagnostyczny z ukrytymi sekretami i adresami IP. |
| `/audit alerts [limit]` | Lite & Pro | `v0.1.1` | Wyświetla ostatnie anomalie na czacie lub w konsoli (domyślnie `10`, maks. `50`). |
| `/audit reload` | Lite & Pro | `v0.1.1` | Atomowo przeładowuje `config.yml` bez restartu serwera. |
| `/audit help` | Lite & Pro | `v0.1.1` | Wyświetla wszystkie dostępne podkomendy `/audit`. |
| `/audit list` | Pro | `v0.1.1` | Wyświetla otwarte kwarantanny z ID, celem, czasem i powodem. |
| `/audit restore <id>` | Pro | `v0.1.1` | Przywraca przedmiot lub ekwipunek z kwarantanny do właściciela. |
| `/audit trace <player|id>` | Pro | `v0.1.1` | Wyświetla łańcuch zdarzeń forensycznych dla gracza lub ID. |
| `/audit mode <mode>` | Pro | `v0.1.1` | Przełącza tryb pracy (`OBSERVE_ONLY` lub `SOFT_QUARANTINE`) w locie. |
| `/audit reconcile` | Pro | `v0.1.1` | Sprawdza i uzgadnia otwarte stany kwarantanny. |

## Uprawnienia

| Uprawnienie | Edycja | Od wersji | Opis |
|---|---|---|---|
| `auditsuite.admin` | Lite & Pro | `v0.1.0` | Dostęp do komend administracyjnych `/audit` (domyślnie: OP). |
| `auditsuite.notify` | Lite & Pro | `v0.1.1` | Otrzymywanie powiadomień w grze z limitem częstotliwości przy nowych anomaliach. |
