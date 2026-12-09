import Foundation

// ============================================================
// MARK: - Vorlesetexte
// ============================================================
//
// Diese Datei braucht nur Foundation, damit pruefen/linux-tests.sh sie
// unter Linux mitprüfen kann.

/// Wie ein Satz klingen soll. Nur die Gerätestimme Thorsten kann das unterscheiden,
/// alle anderen Stimmen sprechen immer normal.
nonisolated enum SprechStimmung: Sendable {
    case normal, froh, leise
}

enum VorleseText {
    /// Einstellung: Jede neue Aufgabe wird von selbst vorgelesen, ohne auf den Lautsprecher zu tippen
    nonisolated static let automatischSchluessel = "autoVorlesen"

    /// Aufgaben mit Lautsprecher. Bei Rechtschreibung würde das Vorlesen die Lösung verraten,
    /// und eine Zahlenmauer lässt sich nicht sinnvoll vorlesen. Das Diktat hat seinen eigenen Knopf.
    nonisolated static func vorlesbar(art: String) -> Bool {
        art != "text" && art != "mauer" && art != Diktat.art
    }

    /// Der Text so, wie er gesprochen wird: ohne Bilder und Emojis,
    /// ohne doppelte Leerzeichen und Zeilenumbrüche.
    nonisolated static func gesprochen(_ text: String) -> String {
        let ohne = text.precomposedStringWithCanonicalMapping.unicodeScalars.filter { s in
            let bild = s.properties.isEmoji && s.value > 0x7F
            return !bild && s.value != 0xFE0F && s.value != 0x200D
        }
        let roh = String(String.UnicodeScalarView(ohne))
        return roh.split(whereSeparator: { $0 == " " || $0 == "\n" || $0 == "\t" })
            .joined(separator: " ")
            .trimmingCharacters(in: .whitespacesAndNewlines)
    }

    /// Sprache aus einem Code wie "de-DE": "de"
    nonisolated static func sprache(_ code: String) -> String {
        String(code.prefix(2)).lowercased()
    }

    /// Was beim Antippen des Lautsprechers in einer Übung gesprochen wird:
    /// Frage und Rechnung, die Zeichen als Wörter.
    nonisolated static func aufgabe(frage: String, rechnung: String) -> String {
        var t = frage + ". " + rechnung
        let tausch: [(String, String)] = [
            ("\n", ". "), (" · ", " mal "), (" : ", " geteilt durch "),
            (" - ", " minus "), (" + ", " plus "), ("=", " gleich "),
            (" ? ", " und "), ("<", " kleiner "), (">", " größer ")
        ]
        for (alt, neu) in tausch { t = t.replacingOccurrences(of: alt, with: neu) }
        return t
    }
}

/// Diktat: Die App liest ein Wort vor, das Kind tippt es, ohne es zu sehen (Aufgabenart "diktat").
/// In `antwort` steht das Wort, in `rechnung` darf ein Satz mit dem Wort stehen. Der Satz wird nur
/// gesprochen und nie gezeigt. Gleiche Regeln wie `logik/Diktat.kt` bei Android.
enum Diktat {
    nonisolated static let art = "diktat"

    /// Erst das Wort, dann der Satz dazu, dann noch einmal das Wort. So diktiert auch die Lehrerin.
    nonisolated static func sprechtext(wort: String, satz: String) -> String {
        let w = VorleseText.gesprochen(wort)
        let s = VorleseText.gesprochen(satz)
        if w.isEmpty { return "" }
        if s.isEmpty { return w + "." }
        let ende = (s.hasSuffix(".") || s.hasSuffix("!") || s.hasSuffix("?")) ? "" : "."
        return w + ". " + s + ende + " " + w + "."
    }
}
