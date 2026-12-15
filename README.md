# DevOps zárófeladat – Kedvezménykalkulátor

## A projekt célja
A feladatban egy egyszerű webes kedvezménykalkulátor készült. A felhasználó megadja az eredeti árat és a kedvezmény mértékét, a program pedig kiszámítja a fizetendő összeget és a megtakarítást. A hangsúly nem a felület összetettségén, hanem a buildelés, tesztelés és telepítés automatizálásán van.

## Felépítés
A Python alkalmazás beépített HTTP-szervert használ, a felület HTML, CSS és JavaScript segítségével működik. A számítást a szerver végzi Decimal típusú számokkal, két tizedesre kerekítve. Az ár 0 és egymilliárd forint közötti, a kedvezmény 0–100 százalék lehet. Hibás adat esetén a szerver HTTP 400 választ ad.

## Állományok
- app.py: szerver és számítási logika.
- index.html: webes felület.
- test_app.py: öt egységteszt, köztük több hibás bemeneti eset.
- smoke.py: a futó alkalmazás három HTTP-ellenőrzése.
- Dockerfile: a futtatható Docker image leírása.
- .github/workflows/ci-cd.yml: a pipeline definíciója.
- .gitignore, .dockerignore: kizárt állományok.
- helyi-tesztek.txt: a helyi futtatás eredménye.

## Helyi futtatás
Python 3.12 ajánlott. A projekt mappájában:

```powershell
python -m unittest -v
python app.py
```

A böngészőben a http://localhost:8000 cím nyitható meg. Egy második terminálban a `python smoke.py` paranccsal ellenőrizhető a futó szerver. A leállítás Ctrl+C-vel történik.

## CI/CD folyamat
A GitHub repositoryba történő push automatikusan elindítja a GitHub Actions workflow-t. A runner letölti a kódot, Docker image-et épít a commit azonosítójával, majd az image-ben futtatja az egységteszteket. Hiba esetén a következő lépések nem futnak le. Siker esetén a docker save létrehozza a discount-app.tar állományt, amelyet a workflow letölthető artifactként tárol. A telepítés előtt az eredeti image törlődik a helyi image-tárolóból, majd a pipeline a mentett artifactot tölti vissza és indítja el. A smoke teszt ellenőrzi a weboldalt, egy helyes számítást és egy hibás kérést. A célkörnyezet a GitHub Actions ideiglenes Linux runnerén belüli Docker sandbox. Ez nem állandó nyilvános tárhely: a konténer a job végén megszűnik.

## GitHub beállítása és igazolás
1. Hozz létre egy üres GitHub repositoryt (README nélkül), például devops-kedvezmeny néven.
2. A kicsomagolt projekt mappájában nyiss PowerShellt. A Git legyen telepítve.
3. Futtasd a következő parancsokat, a repository URL-jét cseréld a sajátodra:

```powershell
git init
git add .
git commit -m "Kedvezmenykalkulator es CI-CD pipeline"
git branch -M main
git remote add origin https://github.com/FELHASZNALO/devops-kedvezmeny.git
git push -u origin main
```

4. A GitHub Actions fülön nyisd meg a futást. Ellenőrizd a Build, Unit tests, Export artifact, Deploy és Verify deployment lépéseket.
5. A futás összegző oldaláról töltsd le a discount-app artifactot. Készíts képernyőképet a sikeres futásról és a Verify deployment naplóról. A dokumentáció mellé add a repository linkjét, a futás linkjét és az artifactot.

## Tesztelés és készre jelentés
A helyi ellenőrzés során mind az öt egységteszt és a három HTTP-ellenőrzés sikerült. Például 10 000 Ft és 20% esetén a fizetendő összeg 8000 Ft, a megtakarítás 2000 Ft. A 101%-os kedvezményt a szerver elutasítja. A Docker build és a GitHub Actions futás még nincs igazolva; a végleges készre jelentés feltétele a sikeres GitHub-futtatás és az artifactból elindított alkalmazás ellenőrzése. A futás után csatolandó bizonyítékok: pipeline képernyőkép, ellenőrzési napló, artifact, repository URL.
