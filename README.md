# Kniha rodu – nástroje pro vlastní rodokmen

Sada nástrojů, ze kterých si s pomocí Clauda sestavíte **knihu rodu** (A4, k tisku do PDF) pro kohokoli z rodiny. V repozitáři **nejsou žádné údaje o skutečných lidech**, jen vymyšlená ukázková rodina Novákových.

## Z čeho to vychází

Pátrání v archivech (matriky, pozemkové knihy) a rodinný web dělá **skill „rodokmen“ pro Claude Code**, jehož autorem je Jindřich Šaršon (upravil a doplnil ho Michal Kos). Je zveřejněný pod licencí MIT:
https://github.com/sarsonj/rodokmen-skill

Tento repozitář k němu přidává vlastní nástroje na **knihu rodu**.

## Co kniha obsahuje

- titulní stranu s malým vějířem a obsah
- **Jak pátráme po předcích** – postup, prameny a statistika (předkové po generacích, úplnost)
- **Vějíř předků** přes celý list, všechny generace (šířka políčka podle počtu známých předků)
- mapu míst rodu, rod v čase, karty nejbližších předků
- domy a statky s historií
- kalendář rodu (narození a úmrtí po měsících)
- **zajímavosti po okruzích** (války, spojení rodů, majetek, domy, řemesla, úřady, vzdělání, rodina, jména, cesty do světa, úmrtí, neobvyklé osudy, rekordy, ostatní) – každý okruh s aspoň dvěma informacemi má vlastní stranu, zbytek listu vyplní perokresba k tématu
- **Jak žili naši předkové** – 11 období od roku 1680 po dnešek (bydlení, jídlo, oblečení, škola, jak si hrály děti, večery…) s perokresbami
- pokračovatele rodu (potomci prarodičů), rod v číslech, otevřené otázky

Každou kapitolu lze vytvořit pro libovolnou osobu z dat – stačí ji vyhledat v horní liště.

## Jak začít

1. Nainstalujte si [Claude Code](https://claude.ai/code) a skill rodokmen (odkaz výše).
2. Napište Claudovi „chci udělat rodokmen“ a začněte tím, co víte z rodiny (jména, data, doklady).
3. Výsledky nechte zapisovat do souborů ve složce `data/` (formát níže, vzor je v ukázce).
4. Spusťte `python3 kniha/build.py`, otevřete `kniha/index.html` v Chrome a dejte **Tisk → Uložit jako PDF** (A4, okraje žádné, s grafikou na pozadí).
5. Kontrola dat: `python3 kontrola/kontrola.py`.

## Formát dat (`data/`)

| soubor | obsah |
|---|---|
| `osoby.json` | seznam osob: `id`, `jmeno`, `pohlavi` (M/F), `otec`, `matka`, `partneri`, `narozen` (`1850-03-14` nebo jen `1850`), `misto_narozeni`, `zemrel`, `misto_umrti`, `povolani`, `zijici`, `stav` (`d` doloženo matrikou, `p` pravděpodobné, `f` z rodinných údajů), `hlavni` (osoba, pro kterou se kniha otevře) |
| `mista.json` | obce se souřadnicemi: `obec`, `lat`, `lon` |
| `domy.json` | domy a jejich historie: `obec`, `cislo`, `nazev`, `udalosti` = `[datum, text, [id osob]]` |
| `zajimavosti.json` | `p`: zajímavosti k osobám `{id: [[text, okruh], …]}`; `a`: souhrnné články `[{t, o, ids, x}]` |
| `zapisy.json` (nepovinné) | přepisy starých zápisů pro stránku „Jak vypadají staré zápisy“ |

Doporučené id: `k1` hlavní osoba, `k2` otec, `k3` matka, dál podle Kekulého číslování (otec osoby *n* má číslo 2*n*, matka 2*n*+1).

## Doporučená pravidla soukromí

- Údaje o rodině nedávejte do veřejného repozitáře – tenhle je veřejný jen proto, že obsahuje vymyšlená data.
- U žijících lidí zveřejňujte na webu nanejvýš jméno a rok narození.
- Rodná čísla nikam nezapisujte.
- Skeny z archivů používejte podle jejich podmínek (většinou je nesmíte dál šířit).

## Perokresby

Kresby se generují skripty v `kresby/` (`python3 kresby/sceny.py`, `python3 kresby/okruhy.py`) a ukládají do JSON, které kniha načítá.
