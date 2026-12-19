<div align="center">

<pre>
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║                  ✦  TRACEVAULT RESEARCH FLEET  ✦                 ║
║                                                                  ║
║                         |\                      _                ║
║                        /| \                    /|                ║
║                       /_|__\                  /_|                ║
║                         |                     / |                ║
║                    _____|____________________/__|____            ║
║                   \_________________________________/            ║
║                    ~~~~~~ ~~~~~ ~~~~~ ~~~~~ ~~~~~~~              ║
║                                                                  ║
║             LOCAL-FIRST RESEARCH DESK · OSINT · FORENSICS        ║
╚══════════════════════════════════════════════════════════════════╝
</pre>

# TRACEVAULT

### YOUR RESEARCH. YOUR RECORDS. YOUR LOCAL VAULT.
### ARAŞTIRMAN. KAYITLARIN. KENDİ BİLGİ KASAN.

[![Python](https://img.shields.io/badge/Python-3.11%2B-c2d879?style=for-the-badge&logo=python&logoColor=11130f)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Local%20App-9bb86a?style=for-the-badge&logo=streamlit&logoColor=11130f)](https://streamlit.io/)
[![Linux](https://img.shields.io/badge/Linux-Kali%20%7C%20Debian-242820?style=for-the-badge&logo=linux&logoColor=d9e6b9)](https://www.kali.org/)
[![License](https://img.shields.io/badge/License-MIT-c2d879?style=for-the-badge)](LICENSE)

**EN** · A local-first workspace for research notes, case records, evidence metadata and integrity reports, source tracking, Wi-Fi observations, virtual network-topology learning, tamper-evident Merkle vault seals, and absence analysis that surfaces what the records are missing.

**TR** · Araştırma notları, vaka kayıtları, kanıt metaverileri ve bütünlük raporları, kaynak takibi, Wi-Fi gözlemleri, sanal ağ topolojisi çalışmaları, kurcalamaya kanıt oluşturan Merkle kasa mühürleri ve kayıtlarda eksik kalanı ortaya çıkaran sessizlik analizi için yerel çalışan bir çalışma alanı.

[English](#-english) · [Türkçe](#-türkçe) · [Quick Start](#-quick-start--hızlı-başlangıç) · [Privacy & Safety](#-privacy-safety--güvenlik)

</div>

---

## At a glance / Bir bakışta

| | English | Türkçe |
|---|---|---|
| **Purpose / Amaç** | A structured personal research desk | Düzenli bir kişisel araştırma masası |
| **Interface / Arayüz** | Dark, retro terminal-inspired UI | Koyu, retro terminal esintili arayüz |
| **Storage / Depolama** | Local SQLite and local files | Yerel SQLite veritabanı ve dosyalar |
| **Notes / Notlar** | Markdown-style notes and `[[wikilinks]]` | Markdown tarzı notlar ve `[[not bağlantıları]]` |
| **Evidence / Kanıt** | File records and SHA-256 checks | Dosya kayıtları ve SHA-256 kontrolleri |
| **Integrity / Bütünlük** | One-pass hash verification and reports | Tek taramada özet doğrulama ve rapor |
| **Vault Seal / Kasa Mührü** | Merkle-tree snapshot of every record, plus selective inclusion proofs | Tüm kayıtların Merkle ağacı anlık görüntüsü ve seçmeli ifşa kanıtları |
| **Negative Space / Sessizlik** | Finds what is missing: unsourced claims, unused sources, gaps, orphans | Eksik olanı bulur: kaynaksız iddialar, kullanılmayan kaynaklar, boşluklar, yalnız notlar |
| **Network Lab / Ağ Laboratuvarı** | Virtual topology for learning | Öğrenme amaçlı sanal topoloji |

## Interface preview / Arayüz önizlemesi

The interface uses a focused, dark research-console look with muted green accents and a navigation sidebar. The following is a **text illustration**, not a screenshot from the running application.

Arayüz, yumuşak yeşil vurgulara ve sol gezinme menüsüne sahip koyu bir araştırma konsolu görünümündedir. Aşağıdaki görsel **metinsel bir çizimdir**; çalışan uygulamadan alınmış ekran görüntüsü değildir.

```text
┌────────────────────────────────────────────────────────────────────────┐
│  TRACEVAULT // FIELD DESK                           LOCAL-FIRST / TR   │
├───────────────────┬────────────────────────────────────────────────────┤
│  NAVIGATION       │  TRACEVAULT                                         │
│                   │  [ READY ] Research · Notes · Cases · Evidence       │
│  > Desk           │                                                     │
│    Knowledge      │  ┌────────────┐ ┌────────────┐ ┌────────────┐       │
│    Graph          │  │ CASE FILES │ │   NOTES    │ │  EVIDENCE  │       │
│    Case Files     │  └────────────┘ └────────────┘ └────────────┘       │
│    Evidence       │                                                     │
│    Integrity      │  QUICK ACCESS                                       │
│    Vault Seal     │  01 / Knowledge Vault     Markdown · tags · links    │
│    Silence Radar  │  02 / Evidence Vault      File record · SHA-256      │
│    Sources        │  03 / Vault Seal          Merkle root · proofs       │
│    Timeline       │  04 / Silence Radar       Negative space · gaps      │
│    Reports        │  05 / Integrity Sweep     Verify all · MD / JSON     │
│    Wi-Fi Radar    │  06 / Network Lab         Virtual devices · links    │
│    Network Lab    │  07 / Reports             Markdown · JSON            │
│                   │                                                     │
│  MODE: LOCAL      │  DATA: STORED ON THIS MACHINE BY DEFAULT             │
└───────────────────┴────────────────────────────────────────────────────┘
```

---

# 🇬🇧 English

## What is TRACEVAULT?

TRACEVAULT is a **local-first research desk** built to help organize research activity in one workspace. It brings together a personal notes vault, note-to-note links, case records, evidence metadata, one-pass evidence integrity reports, source and finding logs, event timelines, case-report exports, a local Wi-Fi information view, a virtual network-topology learning area, **Merkle-sealed vault snapshots with selective inclusion proofs**, and a **negative-space radar** that surfaces missing links, unsupported claims and gaps in the record.

The visual style borrows from classic research terminals: dark panels, restrained green highlights, monospaced labels, and a calm, information-dense layout.

### Feature deck

| Module | Description |
|---|---|
| **Research Desk** | Overview of cases, notes, evidence records, findings and seals, with the latest Merkle root. |
| **Knowledge Vault** | Create, edit, search, tag, and organize notes by folder. Write Markdown and link notes with `[[Exact Note Title]]`. |
| **Knowledge Graph** | Visualize links between notes when a `[[wikilink]]` points to an existing note. |
| **Case Files** | Create case records with a name, description, and status. |
| **Evidence Vault** | Save uploaded files under the local data directory, record metadata, calculate SHA-256, and check a stored file against its recorded digest. |
| **Integrity Sweep** | Re-hash every stored evidence file in one pass, group results into verified, mismatched, missing, or unreadable, then export a Markdown or JSON integrity report. Read-only: it never modifies evidence. |
| **Vault Seal** | Snapshot every record (cases, notes, evidence metadata, sources, findings, events, relationships) into one SHA-256 Merkle root. Later verification reports added, removed and changed records separately. Generate a per-record inclusion proof for selective disclosure without exposing the rest of the vault. |
| **Negative-Space Radar** | Analyse what is *absent*: findings without sources, sources never used, evidence without context, cases missing evidence/events/sources, dangling `[[wikilinks]]`, orphan notes, duplicate titles, duplicate evidence digests, long timeline gaps, and stale open cases. Produces a transparent heuristic score and Markdown/JSON reports. |
| **Sources & Findings** | Record research sources and findings associated with a case. |
| **Timeline** | Record and review events by timestamp, using explicit IANA timezones and UTC-normalized storage. |
| **Report Center** | Export case information as Markdown and JSON. |
| **Wi-Fi Radar** | Display nearby Wi-Fi broadcast details reported by NetworkManager's `nmcli`, when the host system supports it. Handles escaped colons in SSIDs and BSSIDs. |
| **Network Lab** | Assemble a virtual topology with devices such as PCs, laptops, servers, routers, switches, access points, and firewalls. Add virtual links, review basic IP settings, and import/export topology JSON. |
| **Retro Desk UI** | Dark, terminal-inspired styling with muted green accents. |

### What's new in v0.4.0

- **Vault Seal (`Kasa Mührü`):** seal the whole vault into a Merkle root, verify later against the stored manifest, and export the seal as Markdown or JSON.
- **Selective disclosure:** prove that one record was inside a sealed snapshot with a Merkle inclusion proof, without revealing the other records.
- **Negative-Space Radar (`Sessizlik Radarı`):** find unsourced findings, unused sources, context-free evidence, missing timeline/source/evidence pillars, dangling links, orphan notes, duplicate titles or digests, timeline gaps, and stale cases.
- **Fixed:** after “＋ New note”, selecting another note now loads it instead of leaving the blank editor stuck; added a “return to selected note” button.
- **Fixed:** timeline input uses a validated IANA timezone (for example `Europe/Istanbul` or `UTC`) and stores UTC; invalid timezone names show a clear error.
- **Fixed:** Wi-Fi `nmcli -t` parsing now handles backslash-escaped colons and backslashes correctly.
- **Fixed:** Streamlit theme colors now match the dark green terminal UI; `requires-python` matches the documented Python 3.11+ minimum.

### How Vault Seal works

1. **Seal.** Every record in the local SQLite tables (cases, evidence metadata, sources, findings, events, relationships, notes) is canonicalized and hashed into a leaf (`SHA-256`). Leaves are ordered deterministically, combined pairwise up a binary Merkle tree, and reduced to one root.
2. **Store and publish.** The seal stores the root, record count, note and the leaf manifest locally. Copy the **root** somewhere independent (a git commit, e-mail, notebook, or external timestamping service); the locally stored manifest alone does not prove when the root existed.
3. **Verify.** Press **Mührü doğrula**. TRACEVAULT rebuilds the live tree and reports `intact` or lists added, missing and changed records. A mismatch is not proof of bad intent — it is a prompt to document the change.
4. **Selective disclosure.** Pick one record and press **Kanıtı üret**. The resulting JSON contains the leaf hash, sibling path and root. Anyone who has the published root can verify the proof without seeing the rest of the vault.
5. **What is sealed.** The seal covers database records and stored SHA-256 values, not the evidence files themselves. Combine it with **Integrity Sweep** for file-level verification.

```text
leaf = SHA-256(0x00 || canonical_json({kind, id, data}))
node = SHA-256(0x01 || left_hash || right_hash)
odd node is paired with itself · empty vault has a fixed documented root
```

### How Negative-Space Radar works

The radar is a **gap finder, not a verdict**. It checks every analysis category, assigns a small transparent penalty per finding (capped per category), and produces a 0–100 completeness score with bands (`güçlü`, `dengeli`, `kırılgan`, `zayıf`). The score measures structural completeness of the workspace only — not the truth or quality of the research. Notes and wiki links are global and are evaluated across the whole vault even when a case scope is selected.

## Requirements

- Linux is the documented environment; Kali Linux and Debian-based distributions are suitable starting points.
- Python 3.11 or newer.
- Git is needed for the clone-based installation method.
- Wi-Fi Radar needs `nmcli`, NetworkManager, and a compatible wireless adapter. Other modules can be used without running Wi-Fi Radar.
- A modern browser to open the local Streamlit interface.

## Quick Start / Hızlı başlangıç

### Option A: Clone the repository

```bash
git clone https://github.com/raxwqx/TRACEVAULT.git
cd TRACEVAULT
```

### Option B: Download a ZIP from GitHub

1. Open the repository: <https://github.com/raxwqx/TRACEVAULT>
2. Select **Code**.
3. Click **Download ZIP**.
4. Extract the archive.
5. Open a terminal in the extracted `TRACEVAULT` directory.

### Install dependencies

On Kali Linux / Debian-based systems, install Python tools and NetworkManager:

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip network-manager
```

Create a virtual environment and install Python dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
# Optional: test tools (pytest)
python -m pip install -r requirements-dev.txt
```

### Run tests and launch

Run the tests from the repository root:

```bash
PYTHONPATH=. python -m pytest -q
```

Start TRACEVAULT:

```bash
streamlit run app.py
```

Open the address printed in the terminal. The default is usually:

<http://127.0.0.1:8501>

To stop the server, return to the terminal and press `Ctrl+C`. To leave the virtual environment, run `deactivate`.

## Using TRACEVAULT

1. **Open the Research Desk.** Use the sidebar to move between modules.
2. **Build your notes vault.** Create a note, choose a folder, add tags, and write Markdown.
3. **Link related notes.** Type `[[Exact Note Title]]` in a note. For the graph to show the relationship, the target note needs to exist with the matching title.
4. **Create a case.** Add a case record before associating evidence, sources, findings, or events with it.
5. **Record evidence context.** Add files through the Evidence Vault and describe where they came from and why they matter. Preserve important originals separately.
6. **Track sources and findings.** Keep source details and findings linked to the relevant case. Distinguish a source's statement from your own interpretation.
7. **Run an integrity sweep.** Open **Integrity Sweep**, choose all cases or the active case, and review verified, mismatched, missing, and unreadable files. Download the Markdown or JSON report for your records.
8. **Seal the vault.** Open **Vault Seal**, create a seal with a descriptive note, and copy the full Merkle root to a trusted place outside the app. Later, press **Verify** to see whether anything was added, removed or changed.
9. **Share one record safely.** In the same page, use **Inclusion proof**, pick a record and download the proof JSON. Keep the published root with the proof so a third party can verify it.
10. **Look for silence.** Open **Negative-Space Radar**, pick a scope and thresholds, and run the scan. Treat findings as a to-do list of missing context, not as accusations.
11. **Create a timeline.** Record event times with an explicit IANA timezone such as `Europe/Istanbul` or `UTC`; TRACEVAULT stores them normalized to UTC.
12. **Review local Wi-Fi details.** The Wi-Fi Radar reads what the local wireless stack reports. Results vary with hardware, driver, permissions, and NetworkManager configuration.
13. **Practice network design.** Use the Network Lab to add virtual devices and links, review basic configuration checks, and export/import a topology as JSON.
14. **Export reports.** Use the relevant export controls to save case, integrity, seal and negative-space reports.

## Repository layout

```text
TRACEVAULT/
├── app.py                       # Streamlit interface
├── tracevault/
│   ├── __init__.py
│   ├── core.py                  # Case, evidence, integrity and report logic
│   ├── analysis.py              # Negative-Space Radar (absence analysis)
│   ├── seal.py                  # Merkle Vault Seal and inclusion proofs
│   ├── wifi.py                  # nmcli terse-output parser
│   ├── timeutil.py              # ISO-8601 and IANA timezone helpers
│   └── db.py                    # Local SQLite database setup
├── tests/                       # Automated tests
├── .github/workflows/           # GitHub Actions workflows
├── requirements.txt              # Runtime Python dependencies
├── requirements-dev.txt          # Test dependencies
├── CHANGELOG.md                  # Release history
├── SECURITY.md                   # Vulnerability reporting policy
├── .gitignore                   # Excludes local/sensitive files
└── README.md
```

Runtime files and the SQLite database are stored locally under `data/`.

## Troubleshooting

### `ModuleNotFoundError: No module named 'tracevault'`

Make sure the terminal is in the repository root, activate the virtual environment, and run:

```bash
PYTHONPATH=. python -m pytest -q
```

### `streamlit: command not found`

Activate the virtual environment and install the dependencies again:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Wi-Fi Radar does not list networks

Check that `nmcli` is available and inspect NetworkManager's device list:

```bash
command -v nmcli
nmcli device status
nmcli dev wifi list
```

The feature depends on your wireless hardware, driver, permissions, and local system configuration. It may not work in some virtual machines or on systems without a compatible wireless adapter.

### Integrity Sweep reports a missing or mismatched file

- **Missing:** the database still has the record, but the file is not under `data/evidence/`. It may have been moved, renamed, or deleted. Restore the original copy and run the sweep again.
- **Mismatched:** the file exists, but its SHA-256 differs from the recorded digest. Do not overwrite the record; preserve the current file, compare it with your backup/original, and document what changed.
- **Unreadable:** the file exists but its digest could not be computed, usually because of file permissions or an I/O error. Fix access and run the sweep again.
- If you moved the project folder, keep the relative `data/evidence/` structure intact. Absolute paths outside that folder are intentionally rejected by the verifier.

### Vault Seal verification says the vault changed

- **Added / missing / changed records** are listed separately. Review the list before assuming anything malicious; normal edits, new findings or deleted notes also change the root.
- **The seal does not cover evidence files.** Use Integrity Sweep for file contents; the seal covers their database records and recorded digests.
- **Keep the root offline.** A seal is meaningful against a root you published earlier. Store the root in a git commit message, signed e-mail, paper notebook or external timestamping service.
- **A proof only verifies against the matching root.** If the root in the proof does not match the root you published, the proof is for a different snapshot.

### Negative-Space Radar shows issues on a deliberately minimal case

The radar is a completeness checklist, not an error log. A case that legitimately has no sources or events yet will appear as a gap; either add context or treat the score as a reminder. Notes are global, so orphan or dangling-link warnings can refer to notes outside the selected case.

### Port 8501 is busy

Use another port:

```bash
streamlit run app.py --server.port 8502
```

Then open <http://127.0.0.1:8502>.

---

# 🇹🇷 Türkçe

## TRACEVAULT nedir?

TRACEVAULT, araştırma süreçlerini tek bir çalışma alanında düzenlemeye yardımcı olan **yerel çalışan bir araştırma masasıdır**. Kişisel not kasasını, notlar arası bağlantıları, vaka kayıtlarını, kanıt metaverilerini, tek taramalık kanıt bütünlüğü raporlarını, kaynak ve bulgu takibini, olay zaman çizelgesini, vaka raporu dışa aktarmayı, yerel Wi-Fi bilgi ekranını, sanal ağ topolojisi laboratuvarını, **seçmeli ifşa kanıtları içeren Merkle kasa mühürlerini** ve kayıtlarda eksik kalanı ortaya çıkaran **sessizlik radarını** bir araya getirir.

Arayüz dili klasik araştırma terminallerinden ilham alır: koyu paneller, ölçülü yeşil vurgular, monospace etiketler ve bilgi odaklı bir yerleşim.

### Özellik güvertesi

| Modül | Açıklama |
|---|---|
| **Araştırma Masası** | Vaka, not, kanıt kaydı, bulgu ve mühürlerin genel özeti; son Merkle kökü. |
| **Bilgi Kasası** | Not oluşturma, düzenleme, arama, etiketleme ve klasörlere ayırma. Markdown yazabilir, `[[Tam Not Başlığı]]` biçimiyle notları bağlayabilirsin. |
| **Bilgi Grafiği** | `[[not bağlantısı]]` mevcut bir nota işaret ettiğinde notlar arasındaki ilişkiyi görselleştirir. |
| **Vaka Dosyaları** | Ad, açıklama ve durum bilgileri içeren vaka kayıtları oluşturur. |
| **Kanıt Kasası** | Yüklenen dosyaları yerel veri klasörüne kaydeder, metaverilerini tutar, SHA-256 özeti hesaplar ve dosyanın kayıtlı özetle eşleşmesini denetler. |
| **Bütünlük Taraması** | Kayıtlı tüm kanıt dosyalarının SHA-256 özetini tek taramada yeniden hesaplar; doğrulanan, uyuşmayan, eksik ve okunamayan dosyaları gruplar ve Markdown/JSON bütünlük raporu indirir. Salt okunurdur, kanıta dokunmaz. |
| **Kasa Mührü** | Tüm kayıtları (vaka, not, kanıt metaverisi, kaynak, bulgu, olay, ilişki) tek bir SHA-256 Merkle köküne mühürler. Sonraki doğrulama eklenen, silinen ve değişen kayıtları ayrı ayrı gösterir. Tek bir kayıt için, kasanın geri kalanını açıklamadan seçmeli ifşa kanıtı üretir. |
| **Sessizlik Radarı** | **Var olmayanı** analiz eder: kaynaksız bulgular, hiç kullanılmayan kaynaklar, bağlamsız kanıtlar, kanıt/olay/kaynak eksik vakalar, hedefi olmayan `[[not bağlantıları]]`, yalnız notlar, tekrarlanan başlıklar, aynı özetli kanıtlar, uzun zaman çizelgesi boşlukları ve uzun süredir açık vakalar. Şeffaf bir sezgisel skor ile Markdown/JSON raporu üretir. |
| **Kaynaklar ve Bulgular** | Bir vakayla ilişkili kaynakları ve bulguları kaydeder. |
| **Zaman Çizelgesi** | Olayları açık IANA saat dilimleriyle kaydeder ve UTC'ye normalize ederek sıralı incelemeye yardımcı olur. |
| **Rapor Merkezi** | Vaka bilgilerini Markdown ve JSON olarak dışa aktarır. |
| **Wi-Fi Radarı** | Sistem desteklediğinde NetworkManager `nmcli` üzerinden bildirilen yakındaki Wi-Fi yayın bilgilerini gösterir. SSID ve BSSID içindeki kaçışlı iki noktaları doğru işler. |
| **Ağ Laboratuvarı** | PC, laptop, sunucu, router, switch, access point ve firewall gibi sanal cihazlarla topoloji kurar. Sanal bağlantılar ekleyebilir, temel IP ayarlarını inceleyebilir ve topolojiyi JSON olarak içe/dışa aktarabilirsin. |
| **Retro Arayüz** | Yumuşak yeşil vurgulara sahip koyu, terminal esintili görünüm. |

### v0.4.0 yenilikleri

- **Kasa Mührü:** Tüm kasayı Merkle köküne mühürle, kayıtlı manifestle sonradan doğrula ve mührü Markdown veya JSON olarak indir.
- **Seçmeli ifşa:** Tek bir kaydın mühürlü anlık görüntüde bulunduğunu Merkle dahil etme kanıtıyla, diğer kayıtları açıklamadan kanıtla.
- **Sessizlik Radarı:** Kaynaksız bulgular, kullanılmayan kaynaklar, bağlamsız kanıtlar, eksik zaman çizelgesi/kaynak/kanıt, kopuk not bağlantıları, yalnız notlar, tekrarlanan başlık veya özetler, zaman boşlukları ve bayat vakaları bul.
- **Düzeltildi:** “＋ Yeni not” sonrasında başka bir not seçildiğinde boş editörde takılmak yerine o not yükleniyor; ayrıca “Seçili nota dön” düğmesi eklendi.
- **Düzeltildi:** Zaman çizelgesi girişi doğrulanan bir IANA saat dilimi (`Europe/Istanbul`, `UTC`, …) kullanıyor ve UTC olarak saklıyor; geçersiz saat dilimi adı açık hata gösteriyor.
- **Düzeltildi:** Wi-Fi `nmcli -t` çıktısı ters bölüyle kaçışlanmış iki nokta ve ters bölüleri doğru ayrıştırıyor.
- **Düzeltildi:** Streamlit tema renkleri koyu yeşil terminal arayüzüyle uyumlu; `requires-python` belgelenen Python 3.11+ alt sınırıyla eşleşiyor.

### Kasa Mührü nasıl çalışır?

1. **Mühürle.** Yerel SQLite tablolarındaki her kayıt (vaka, kanıt metaverisi, kaynak, bulgu, olay, ilişki, not) kanonik JSON'a çevrilip SHA-256 yaprak özetine dönüştürülür. Yapraklar deterministik sırayla ikili Merkle ağacında birleştirilir ve tek bir kök elde edilir.
2. **Sakla ve yayımla.** Mühür; kökü, kayıt sayısını, notu ve yaprak manifestini yerelde saklar. **Kök değerini** bağımsız bir yere kopyala (bir git commit'i, e-posta, not defteri veya harici zaman damgası). Yalnızca yerel manifest, kökün ne zaman var olduğunu kanıtlamaz.
3. **Doğrula.** **Mührü doğrula** düğmesine bas. TRACEVAULT canlı ağacı yeniden kurar ve `intact` ya da eklenen, silinen, değişen kayıt listesini gösterir. Uyuşmazlık kötü niyet kanıtı değildir; değişikliği belgelemek için bir işarettir.
4. **Seçmeli ifşa.** Tek bir kayıt seçip **Kanıtı üret** düğmesine bas. JSON çıktısı yaprak özetini, kardeş yolunu ve kökü içerir. Yayımlanan köke sahip herkes, kasanın geri kalanını görmeden kanıtı doğrulayabilir.
5. **Neyi mühürler?** Mühür, kanıt dosyalarının kendisini değil veritabanı kayıtlarını ve kayıtlı SHA-256 değerlerini kapsar. Dosya düzeyi doğrulama için **Bütünlük Taraması** ile birlikte kullan.

```text
yaprak = SHA-256(0x00 || canonical_json({kind, id, data}))
düğüm  = SHA-256(0x01 || sol_özet || sağ_özet)
tek düğüm kendisiyle eşleşir · boş kasanın sabit ve belgelenmiş bir kökü vardır
```

### Sessizlik Radarı nasıl çalışır?

Radar bir **boşluk bulucudur, hüküm değil**. Her analiz kategorisini denetler, bulgu başına küçük ve şeffaf bir ceza uygular (kategori başına üst sınırla) ve 0–100 arası bir tamamlanma skoru ile bant üretir (`güçlü`, `dengeli`, `kırılgan`, `zayıf`). Skor yalnızca çalışma alanının yapısal bütünlüğünü ölçer; araştırmanın doğruluğunu veya kalitesini ölçmez. Notlar ve not bağlantıları globaldir; vaka kapsamı seçilse bile tüm kasa üzerinden değerlendirilir.

## Gereksinimler

- Belgelenen ortam Linux'tur; Kali Linux ve Debian tabanlı dağıtımlar iyi bir başlangıçtır.
- Python 3.11 veya üzeri.
- Git ile klonlama yöntemi için Git gerekir.
- Wi-Fi Radarı için `nmcli`, NetworkManager ve uyumlu kablosuz adaptör gerekir. Wi-Fi Radar kullanılmadan diğer modüller de açılabilir.
- Yerel Streamlit arayüzünü açmak için güncel bir tarayıcı gerekir.

## Kurulum ve hızlı başlangıç

### Seçenek A: Depoyu Git ile klonla

```bash
git clone https://github.com/raxwqx/TRACEVAULT.git
cd TRACEVAULT
```

### Seçenek B: GitHub üzerinden ZIP indir

1. Depoyu aç: <https://github.com/raxwqx/TRACEVAULT>
2. **Code** düğmesine bas.
3. **Download ZIP** seçeneğini seç.
4. ZIP dosyasını çıkart.
5. Çıkarttığın `TRACEVAULT` klasöründe terminal aç.

### Bağımlılıkları kur

Kali Linux / Debian tabanlı sistemlerde Python araçlarını ve NetworkManager'ı yükle:

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip network-manager
```

Sanal ortam oluştur ve Python bağımlılıklarını yükle:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
# İsteğe bağlı: test araçları (pytest)
python -m pip install -r requirements-dev.txt
```

### Testleri çalıştır ve uygulamayı başlat

Komutları depo kök klasöründe çalıştır:

```bash
PYTHONPATH=. python -m pytest -q
```

TRACEVAULT'ı başlat:

```bash
streamlit run app.py
```

Terminalde gösterilen adresi aç. Varsayılan adres genellikle şudur:

<http://127.0.0.1:8501>

Sunucuyu durdurmak için terminale dönüp `Ctrl+C` tuşlarına bas. Sanal ortamdan çıkmak için `deactivate` yaz.

## TRACEVAULT nasıl kullanılır?

1. **Araştırma Masası'nı aç.** Sol menüden bölümler arasında dolaş.
2. **Bilgi kasanı oluştur.** Bir not aç, klasörünü seç, etiket ekle ve Markdown içeriğini yaz.
3. **İlgili notları bağla.** Notun içine `[[Tam Not Başlığı]]` yaz. Grafikte ilişkinin görünmesi için hedef notun aynı başlıkla mevcut olması gerekir.
4. **Vaka oluştur.** Kanıtları, kaynakları, bulguları veya olayları ilişkilendirmeden önce vaka kaydı aç.
5. **Kanıt bağlamını kaydet.** Kanıt Kasası'na dosya eklerken nereden geldiğini ve neden önemli olduğunu açıkla. Önemli materyallerin orijinalini ayrıca koru.
6. **Kaynakları ve bulguları takip et.** Kaynak ayrıntılarını ve bulguları ilgili vakayla ilişkilendir. Kaynağın söylediği şeyle kendi yorumunu birbirinden ayır.
7. **Bütünlük taraması yap.** **Bütünlük Taraması** bölümünü aç, tüm vakaları veya aktif vakayı seç; doğrulanan, uyuşmayan, eksik ve okunamayan dosyaları incele. Kayıtların için Markdown veya JSON raporu indir.
8. **Kasayı mühürle.** **Kasa Mührü** bölümünü aç, açıklayıcı bir notla mühür oluştur ve tam Merkle kökünü uygulama dışında güvenilir bir yere kopyala. Sonra **Mührü doğrula** ile eklenen, silinen veya değişen bir şey olup olmadığını gör.
9. **Tek kaydı güvenle paylaş.** Aynı sayfada **Seçmeli ifşa kanıtı** bölümünden kaydı seç ve kanıt JSON'unu indir. Üçüncü tarafın doğrulayabilmesi için yayımlanan kökü kanıtla birlikte sakla.
10. **Sessizliğe bak.** **Sessizlik Radarı**'nı aç, kapsam ve eşikleri seçip taramayı çalıştır. Sonuçları suçlama değil, eksik bağlam için yapılacaklar listesi olarak değerlendir.
11. **Zaman çizelgesi hazırla.** Olay saatlerini `Europe/Istanbul` veya `UTC` gibi açık bir IANA saat dilimiyle gir; TRACEVAULT bunları UTC'ye normalize ederek saklar.
12. **Yerel Wi-Fi bilgilerini incele.** Wi-Fi Radarı, yerel kablosuz sistemin bildirdiği verileri okur. Sonuçlar donanım, sürücü, izinler ve NetworkManager yapılandırmasına göre değişebilir.
13. **Ağ tasarımını çalış.** Ağ Laboratuvarı'na sanal cihazlar ve bağlantılar ekle, temel yapılandırma kontrollerini incele ve topolojiyi JSON olarak dışa aktar veya içe aktar.
14. **Raporları dışa aktar.** İlgili dışa aktarma kontrolleriyle vaka, bütünlük, mühür ve sessizlik raporlarını kaydet.

## Depo klasör yapısı

```text
TRACEVAULT/
├── app.py                       # Streamlit arayüzü
├── tracevault/
│   ├── __init__.py
│   ├── core.py                  # Vaka, kanıt, bütünlük ve rapor mantığı
│   ├── analysis.py              # Sessizlik Radarı (eksik analizi)
│   ├── seal.py                  # Merkle Kasa Mührü ve ifşa kanıtları
│   ├── wifi.py                  # nmcli terse çıktı ayrıştırıcı
│   ├── timeutil.py              # ISO-8601 ve IANA saat dilimi yardımcıları
│   └── db.py                    # Yerel SQLite veritabanı kurulumu
├── tests/                       # Otomatik testler
├── .github/workflows/           # GitHub Actions iş akışları
├── requirements.txt              # Çalışma zamanı bağımlılıkları
├── requirements-dev.txt          # Test bağımlılıkları
├── CHANGELOG.md                  # Sürüm geçmişi
├── SECURITY.md                   # Güvenlik açığı bildirim politikası
├── .gitignore                   # Yerel/hassas dosyaları dışlar
└── README.md
```

Çalışma sırasında oluşturulan dosyalar ve SQLite veritabanı yerel `data/` klasöründe tutulur.

## Sorun giderme

### `ModuleNotFoundError: No module named 'tracevault'`

Terminalin depo kök klasöründe olduğundan emin ol, sanal ortamı etkinleştir ve komutu çalıştır:

```bash
PYTHONPATH=. python -m pytest -q
```

### `streamlit: command not found`

Sanal ortamı etkinleştir ve bağımlılıkları yeniden yükle:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Wi-Fi Radarı ağları listelemiyor

`nmcli` komutunun bulunduğunu kontrol et ve NetworkManager aygıt listesini incele:

```bash
command -v nmcli
nmcli device status
nmcli dev wifi list
```

Bu özellik kablosuz donanıma, sürücüye, izinlere ve sistem yapılandırmasına bağlıdır. Bazı sanal makinelerde veya uyumlu kablosuz adaptörü olmayan sistemlerde çalışmayabilir.

### Bütünlük Taraması eksik veya uyuşmayan dosya bildiriyor

- **Dosya yok:** Veritabanında kayıt duruyor, ancak dosya `data/evidence/` altında değil. Taşınmış, adı değişmiş veya silinmiş olabilir. Orijinal kopyayı geri yükleyip taramayı yeniden çalıştır.
- **Uyuşmuyor:** Dosya mevcut, ancak SHA-256 özeti kayıtlı özetten farklı. Kaydı üzerine yazma; mevcut dosyayı koru, yedek/orijinal ile karşılaştır ve neyin değiştiğini belgele.
- **Okunamadı:** Dosya mevcut, ancak dosya izinleri veya G/Ç hatası nedeniyle özet hesaplanamadı. Erişimi düzeltip taramayı yeniden çalıştır.
- Proje klasörünü taşıdıysan `data/evidence/` göreli yapısını koru. Bu klasör dışındaki mutlak yollar doğrulayıcı tarafından bilinçli olarak reddedilir.

### Kasa Mührü doğrulaması kasanın değiştiğini söylüyor

- **Eklenen / eksik / değişen kayıtlar** ayrı listelenir. Kötü niyet varsaymadan önce listeyi incele; normal düzenlemeler, yeni bulgular veya silinen notlar da kökü değiştirir.
- **Mühür kanıt dosyalarını kapsamaz.** Dosya içerikleri için Bütünlük Taraması'nı kullan; mühür veritabanı kayıtlarını ve kayıtlı özetleri kapsar.
- **Kökü çevrimdışı sakla.** Mühür, daha önce yayımladığın bir köke göre anlam kazanır. Kökü bir git commit mesajına, imzalı e-postaya, kâğıt deftere veya harici zaman damgası hizmetine kaydet.
- **Kanıt yalnızca eşleşen köke göre doğrulanır.** Kanıttaki kök yayımladığın kökle aynı değilse kanıt başka bir anlık görüntüye aittir.

### Sessizlik Radarı bilinçli olarak küçük bir vakada sorun gösteriyor

Radar bir hata günlüğü değil, tamamlanma kontrol listesidir. Henüz kaynağı veya olayı olmayan bir vaka boşluk olarak görünür; bağlam ekle ya da skoru hatırlatıcı olarak değerlendir. Notlar globaldir; yalnız not veya kopuk bağlantı uyarıları seçili vaka dışındaki notlara da işaret edebilir.

### 8501 portu kullanımda

Farklı bir port kullan:

```bash
streamlit run app.py --server.port 8502
```

Ardından <http://127.0.0.1:8502> adresini aç.

---

## 🔐 Privacy, Safety & Güvenlik

### English

TRACEVAULT is designed for local-first use, but **local storage is not encryption**. Someone with access to your computer account or files may be able to read data stored on the machine.

- **Keep private records private.** The local `data/` directory may contain a database and uploaded evidence. Do not push real case records, personal data, credentials, or sensitive evidence to a public repository.
- **Review before every push.** Run `git status` and make sure data files, exports, secrets, and virtual environments are not being committed.
- **Preserve originals.** For important forensic material, keep an untouched original and conduct checks on a copy where practical.
- **Understand SHA-256.** A matching digest indicates that a checked file matches the recorded hash. By itself, it does not establish who created the file, where it originated, whether its contents are true, or whether it is legally admissible.
- **Integrity Sweep is read-only.** It reads files to compute SHA-256 and never modifies, moves, or deletes evidence. Reports may still reveal file names and digests; review them before sharing.
- **A Vault Seal is only as strong as its published root.** The leaf manifest is stored in the local database, so someone with write access could rebuild an old seal unless you published the root somewhere independent. The seal hashes database records and recorded digests; it does not hash the evidence files themselves and does not by itself prove who created them or when.
- **Inclusion proofs reveal one record's hash and label.** The proof JSON includes the record label, leaf hash, sibling hashes and root. Review it before sharing, and never treat a locally generated proof as timestamped unless the root was anchored externally.
- **Negative-Space Radar is heuristic.** Missing links, unused sources or short timelines are prompts for review, not evidence of wrongdoing. The score measures structural completeness only.
- **Wi-Fi Radar is observational.** It lists broadcast details made visible by the local wireless stack. It is not a password-cracking, packet-interception, disconnection, or unauthorized-access tool.
- **Network Lab is virtual.** It does not run Cisco IOS, emulate physical hardware, or send real network packets through the simulated topology.
- **Get permission.** Use TRACEVAULT for your own records, authorized investigations, learning, and lawful OSINT work.

### Türkçe

TRACEVAULT yerel kullanım için tasarlanmıştır; ancak **yerel depolama şifreleme demek değildir**. Bilgisayar hesabına veya dosyalara erişebilen biri, cihazdaki verileri okuyabilir.

- **Özel kayıtları gizli tut.** Yerel `data/` klasörü veritabanı ve yüklenen kanıtları içerebilir. Gerçek vaka kayıtlarını, kişisel verileri, parolaları veya hassas kanıtları herkese açık depoya gönderme.
- **Her gönderimden önce kontrol et.** `git status` çalıştır; veri dosyalarının, dışa aktarımların, sırların ve sanal ortamların commit edilmediğinden emin ol.
- **Orijinal materyali koru.** Önemli adli materyallerde değişmemiş bir orijinal bulundur ve mümkün olduğunda kontrolleri kopya üzerinde yap.
- **SHA-256'nın sınırlarını bil.** Hash eşleşmesi, kontrol edilen dosyanın kayıtlı özetle aynı olduğunu gösterir. Tek başına dosyayı kimin oluşturduğunu, kaynağını, içeriğinin doğruluğunu veya hukuki geçerliliğini kanıtlamaz.
- **Bütünlük Taraması salt okunurdur.** SHA-256 hesaplamak için dosyaları okur; kanıtı değiştirmez, taşımaz veya silmez. Raporlar yine de dosya adlarını ve özetleri içerebilir; paylaşmadan önce gözden geçir.
- **Kasa Mührü, yayımlanan kökü kadar güçlüdür.** Yaprak manifesti yerel veritabanında tutulur; kökü bağımsız bir yerde yayımlamadıysan yazma erişimi olan biri eski bir mührü yeniden üretebilir. Mühür, veritabanı kayıtlarını ve kayıtlı özetleri kapsar; kanıt dosyalarının kendisini hash'lemez ve tek başına dosyayı kimin ne zaman oluşturduğunu kanıtlamaz.
- **İfşa kanıtları bir kaydın özetini ve etiketini içerir.** Kanıt JSON'u kayıt etiketini, yaprak özetini, kardeş özetleri ve kökü içerir. Paylaşmadan önce gözden geçir; kök harici olarak sabitlenmedikçe yerel kanıtı zaman damgalı sayma.
- **Sessizlik Radarı sezgiseldir.** Eksik bağlantılar, kullanılmayan kaynaklar veya kısa zaman çizelgeleri inceleme hatırlatıcısıdır; kötü niyet kanıtı değildir. Skor yalnızca yapısal tamamlanmayı ölçer.
- **Wi-Fi Radarı gözlem amaçlıdır.** Yerel kablosuz sistemin görünür kıldığı yayın bilgilerini listeler. Parola kırma, paket ele geçirme, bağlantı kesme veya izinsiz erişim aracı değildir.
- **Ağ Laboratuvarı sanaldır.** Cisco IOS çalıştırmaz, fiziksel donanımı emüle etmez ve sanal topoloji üzerinden gerçek ağ paketi göndermez.
- **İzin al.** TRACEVAULT'ı kendi kayıtların, izinli incelemeler, öğrenme ve hukuka uygun OSINT çalışmaları için kullan.

## 🧪 Testing / Testler

Run from the repository root with the test dependencies installed:

```bash
python -m pip install -r requirements-dev.txt
PYTHONPATH=. python -m pytest -q
```

Bağımlılıklar kurulu durumdayken depo kökünde aynı komutu çalıştır:

```bash
python -m pip install -r requirements-dev.txt
PYTHONPATH=. python -m pytest -q
```

## 🤝 Contributing / Katkı

Bug reports, documentation improvements, and code contributions are welcome. For code changes, run the tests and describe the purpose of your change clearly in the pull request.

Hata bildirimleri, dokümantasyon iyileştirmeleri ve kod katkıları memnuniyetle karşılanır. Kod değişikliklerinde testleri çalıştır ve pull request içinde değişikliğin amacını açıkça belirt. Hassas vaka verilerini, kişisel bilgileri veya kanıt dosyalarını issue ya da pull request içine ekleme.

## 📜 License / Lisans

TRACEVAULT is distributed under the MIT License. See [`LICENSE`](LICENSE) for the full license text.

TRACEVAULT MIT lisansı altında dağıtılır. Lisans metninin tamamı için [`LICENSE`](LICENSE) dosyasına bak.

---

<div align="center">

<pre>
            /\
           /  \       TRACEVAULT
      ____/____\____________________________
      \____________________________________/
          ~~~~~ ~~~~~ ~~~~~ ~~~~~
       LOCAL-FIRST · RESEARCH · RECORD · REVIEW
</pre>

**Keep your notes connected. Keep your evidence considered.**  
**Notlarını ilişkilendir. Kanıtlarını dikkatle değerlendir.**

</div>
