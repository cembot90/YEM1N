import Foundation
import SwiftData
import Testing
@testable import YEM1N

// Eingefügte Arbeiten: Diktat und Antworten zum Antippen müssen so ankommen, wie die Übung sie braucht.

@MainActor
struct PaketImportTests {
    /// Was die Übung von einer Aufgabe braucht, als einfache Werte.
    /// Die Datenbank im Speicher lebt nur in dieser Funktion, ihre Einträge dürfen sie nicht überleben.
    private struct Gelesen {
        let art: String
        let rechnung: String
        let antwort: String
        let optionen: [String]
    }

    private func eingefuegt(_ json: String) throws -> [Gelesen] {
        let schema = Schema([Klassenarbeit.self, Uebung.self, Aufgabe.self, RundenErgebnis.self])
        let einstellung = ModelConfiguration(schema: schema, isStoredInMemoryOnly: true,
                                             groupContainer: .none, cloudKitDatabase: .none)
        let container = try ModelContainer(for: schema, configurations: einstellung)
        let context = container.mainContext
        let paket = try JSONDecoder().decode(ArbeitPaket.self, from: Data(json.utf8))
        PaketImport.einfuegen(paket, in: context)
        try context.save()
        let arbeit = try #require(try context.fetch(FetchDescriptor<Klassenarbeit>()).first)
        let aufgaben = try #require(arbeit.uebungen.first).sortierteAufgaben
        return withExtendedLifetime(container) {
            aufgaben.map { Gelesen(art: $0.art, rechnung: $0.rechnung, antwort: $0.antwort, optionen: $0.optionenListe) }
        }
    }

    @Test func diktatBehaeltWortUndSatz() throws {
        let a = try eingefuegt("""
        {"klasse":"Klasse 3","fach":"Deutsch","arbeit":"Diktat","uebungen":[{"titel":"Wörter","aufgaben":[
        {"art":"diktat","frage":"Hör zu und schreibe.","rechnung":"Ich schicke dir einen Gruß.","antwort":"der Gruß"}]}]}
        """)
        #expect(a.count == 1)
        #expect(a[0].art == Diktat.art)
        #expect(a[0].antwort == "der Gruß")
        #expect(a[0].rechnung == "Ich schicke dir einen Gruß.")
    }

    @Test func antippenInNormalenArbeitenHatKnoepfe() throws {
        let a = try eingefuegt("""
        {"klasse":"Klasse 3","fach":"Deutsch","arbeit":"Wortarten","uebungen":[{"titel":"Nomen","aufgaben":[
        {"art":"wahl","frage":"Welche Wortart ist das?","rechnung":"Zahn","antwort":"Nomen",
         "optionen":["Nomen","Verb","Adjektiv"]}]}]}
        """)
        #expect(a[0].optionen == ["Nomen", "Verb", "Adjektiv"])
        #expect(a[0].rechnung == "Zahn")
    }

    @Test func vorschulPaketeBleibenWieBisher() throws {
        let a = try eingefuegt("""
        {"klasse":"Vorschule","fach":"Vorschule","arbeit":"Tiere","uebungen":[{"titel":"Tiere","aufgaben":[
        {"art":"wahl","frage":"Wie viele?","bild":"🐶🐶","antwort":"2","optionen":["1","2","3"]}]}]}
        """)
        #expect(a[0].rechnung == "🐶🐶")
        #expect(a[0].optionen.isEmpty)
    }
}
