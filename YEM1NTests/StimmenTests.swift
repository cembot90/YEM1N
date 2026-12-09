import Foundation
import Testing
@testable import YEM1N

// Natürliche Stimmen: Vorlesetexte, Pakete der Gerätestimmen und das Auspacken.

@MainActor
struct StimmenTests {

    // MARK: Vorlesetexte

    @Test func bilderUndLeerzeichenZaehlenNicht() {
        #expect(VorleseText.gesprochen("🍎 Hallo  Welt! ❤️\n") == "Hallo Welt!")
        #expect(VorleseText.gesprochen("🦉 Super!") == "Super!")
        #expect(VorleseText.sprache("de-DE") == "de")
        // Vorlesen gibt es für Rechnen, Vergleichen, Antippen, aber nicht für Rechtschreibung und Mauern
        #expect(VorleseText.vorlesbar(art: "zahl") && VorleseText.vorlesbar(art: "rest"))
        #expect(VorleseText.vorlesbar(art: "vergleich") && VorleseText.vorlesbar(art: "wahl"))
        #expect(!VorleseText.vorlesbar(art: "text") && !VorleseText.vorlesbar(art: "mauer"))
        #expect(VorleseText.gesprochen("Es sind 7.") == "Es sind 7.")
    }

    @Test func aufgabeWirdInWortenGesprochen() {
        let t = VorleseText.aufgabe(frage: "Rechne", rechnung: "7 · 8 =")
        #expect(t.contains("7 mal 8"))
        #expect(t.contains("gleich"))
        #expect(!t.contains("·"))
    }

    // MARK: Diktat

    @Test func diktatSprichtWortSatzWort() {
        #expect(Diktat.sprechtext(wort: "der Gruß", satz: "Ich schicke dir einen Gruß.")
                == "der Gruß. Ich schicke dir einen Gruß. der Gruß.")
        #expect(Diktat.sprechtext(wort: "beißt", satz: "Der Hund beißt nicht") == "beißt. Der Hund beißt nicht. beißt.")
        #expect(Diktat.sprechtext(wort: "Floß", satz: "Wo ist das Floß?") == "Floß. Wo ist das Floß? Floß.")
        #expect(Diktat.sprechtext(wort: "zehn", satz: "") == "zehn.")
        #expect(Diktat.sprechtext(wort: "", satz: "Ein Satz.") == "")
    }

    @Test func diktatHatKeinenNormalenLautsprecherAberEinenZweitenVersuch() {
        #expect(!VorleseText.vorlesbar(art: Diktat.art))
        #expect(ZweiterVersuch.erlaubt(art: Diktat.art, optionen: 0, probe: false))
    }

    // MARK: Pakete

    @Test func paketeSindVollstaendig() {
        let alle = [GeraetePaket.aussprache] + GeraetePaket.stimmen
        #expect(Set(alle.map(\.id)).count == alle.count)
        for p in alle {
            #expect(p.url != nil, "\(p.id)")
            #expect(p.sha256.count == 64 && p.sha256.allSatisfy(\.isHexDigit), "\(p.id)")
            #expect(p.bytes > 0 && p.bytes % 512 == 0, "\(p.id): tar ist immer ein Vielfaches von 512")
        }
        #expect(GeraetePaket.fuer(sprache: "de")?.name == "Thorsten")
        #expect(GeraetePaket.fuer(sprache: "tr")?.name == "Fahrettin")
        #expect(GeraetePaket.fuer(sprache: "en")?.name == "Cori")
        #expect(GeraetePaket.fuer(sprache: "it") == nil)
    }

    @Test func thorstenIstDieKlareFassung() {
        guard let p = GeraetePaket.fuer(sprache: "de") else {
            Issue.record("Thorsten fehlt")
            return
        }
        // Die Fassung mit Gefühlen hatte zu viel Hall
        #expect(p.id == "de-thorsten-2")
        #expect(p.sprecher(.normal) == 0 && p.sprecher(.froh) == 0 && p.sprecher(.leise) == 0)
    }

    @Test func alteFassungenWerdenAufgeraeumt() throws {
        let wurzel = Self.ordner()
        defer { try? FileManager.default.removeItem(at: wurzel) }
        try Data().write(to: wurzel.appendingPathComponent("de-thorsten-1.fertig"))
        try Data().write(to: wurzel.appendingPathComponent("espeak-1.fertig"))
        StimmOrt.aufraeumen(in: wurzel)
        #expect(!FileManager.default.fileExists(atPath: wurzel.appendingPathComponent("de-thorsten-1.fertig").path))
        #expect(FileManager.default.fileExists(atPath: wurzel.appendingPathComponent("espeak-1.fertig").path))
    }

    // MARK: Auspacken

    /// Baut ein kleines tar so, wie es packen.py macht.
    static func tar(_ eintraege: [(String, Data?)]) -> Data {
        var d = Data()
        for (name, inhalt) in eintraege {
            var kopf = [UInt8](repeating: 0, count: 512)
            func schreibe(_ s: String, _ an: Int) {
                for (i, b) in s.utf8.enumerated() { kopf[an + i] = b }
            }
            schreibe(name, 0)
            schreibe("0000644\0", 100)
            let groesse = inhalt?.count ?? 0
            schreibe(String(format: "%011o", groesse) + "\0", 124)
            kopf[156] = inhalt == nil ? UInt8(ascii: "5") : UInt8(ascii: "0")
            schreibe("ustar\0", 257)
            d.append(contentsOf: kopf)
            if let inhalt {
                d.append(inhalt)
                d.append(Data(count: (512 - inhalt.count % 512) % 512))
            }
        }
        d.append(Data(count: 1024))
        return d
    }

    static func ordner() -> URL {
        let u = FileManager.default.temporaryDirectory.appendingPathComponent("stimmen-test-" + UUID().uuidString)
        try? FileManager.default.createDirectory(at: u, withIntermediateDirectories: true)
        return u
    }

    @Test func tarWirdAusgepackt() throws {
        let wurzel = Self.ordner()
        defer { try? FileManager.default.removeItem(at: wurzel) }
        let gross = Data((0..<1500).map { UInt8($0 % 251) })
        let datei = wurzel.appendingPathComponent("p.tar")
        try Self.tar([
            ("espeak-ng-data/", nil),
            ("espeak-ng-data/de_dict", Data("hallo".utf8)),
            ("espeak-ng-data/lang/gmw/de", gross)
        ]).write(to: datei)
        let ziel = wurzel.appendingPathComponent("aus")
        let n = try TarAuspacker.auspacken(datei, nach: ziel)
        #expect(n == 2)
        #expect(try Data(contentsOf: ziel.appendingPathComponent("espeak-ng-data/de_dict")) == Data("hallo".utf8))
        #expect(try Data(contentsOf: ziel.appendingPathComponent("espeak-ng-data/lang/gmw/de")) == gross)
    }

    @Test func tarDarfNichtAusDemOrdnerHeraus() throws {
        let wurzel = Self.ordner()
        defer { try? FileManager.default.removeItem(at: wurzel) }
        let datei = wurzel.appendingPathComponent("boese.tar")
        try Self.tar([("../weg.txt", Data("x".utf8))]).write(to: datei)
        #expect(throws: TarAuspacker.Fehler.self) {
            try TarAuspacker.auspacken(datei, nach: wurzel.appendingPathComponent("aus"))
        }
        #expect(!TarAuspacker.sicher("/etc/passwd"))
        #expect(TarAuspacker.sicher("de-thorsten/stimme.onnx"))
    }

    @Test func stimmeEinrichtenUndEntfernen() throws {
        let wurzel = Self.ordner()
        defer { try? FileManager.default.removeItem(at: wurzel) }
        guard let p = GeraetePaket.fuer(sprache: "tr") else { return }
        let datei = wurzel.appendingPathComponent("tr.tar")
        try Self.tar([
            (p.ordner + "/stimme.onnx", Data("modell".utf8)),
            (p.ordner + "/tokens.txt", Data("_ 0".utf8))
        ]).write(to: datei)
        #expect(!StimmOrt.installiert(p, in: wurzel))
        try StimmOrt.einrichten(p, aus: datei, in: wurzel)
        #expect(StimmOrt.installiert(p, in: wurzel))
        #expect(FileManager.default.fileExists(atPath: StimmOrt.ordner(p, in: wurzel).appendingPathComponent("tokens.txt").path))
        // Ein zweites Mal ersetzt die alte Fassung ohne Fehler
        try StimmOrt.einrichten(p, aus: datei, in: wurzel)
        StimmOrt.entfernen(p, in: wurzel)
        #expect(!StimmOrt.installiert(p, in: wurzel))
    }

    @Test func paketOhneOrdnerWirdAbgelehnt() throws {
        let wurzel = Self.ordner()
        defer { try? FileManager.default.removeItem(at: wurzel) }
        guard let p = GeraetePaket.fuer(sprache: "de") else { return }
        let datei = wurzel.appendingPathComponent("falsch.tar")
        try Self.tar([("etwas/anderes.txt", Data("x".utf8))]).write(to: datei)
        #expect(throws: TarAuspacker.Fehler.self) {
            try StimmOrt.einrichten(p, aus: datei, in: wurzel)
        }
        #expect(!StimmOrt.installiert(p, in: wurzel))
    }
}
