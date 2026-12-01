# ModularKit--11_3-
11_3 Ragan Lena, Oliwia Madej, Zofia Płochocka

## Projekt UE5 – jak pracujemy

### 1. Utworzenie projektu (jedna osoba)
1. Unreal Engine 5 → wybrany szablon, typ projektu **Blueprint**, platforma **Desktop**, Variant **ALL**.
2. Lokalizacja projektu: folder tego repozytorium (np. `.../GitHub/ModularKit--11_3-`).
3. `.gitignore` w głównym folderze repo działa też dla projektu w podfolderze, więc nic nie trzeba kopiować.
4. **Zamknij Unreala**, uruchom `sh Tools/check_repo.sh` (powinno wyjść ok. 600 plików, bez `Binaries/`, `Saved/`, `Intermediate/`).
5. Commit + push na `main`, potem zmerguj `main` do swoich gałęzi.

### 2. Reszta zespołu
1. Sklonuj repo (lub `git pull`), otwórz plik `.uproject`.
2. Każda osoba tworzy **własny pusty poziom outdoor**: *File → New Level → Basic*, zapis w `Content/Maps/` jako `L_<Imię>` (np. `L_Oliwia`).
   Domyślny poziom zostaje pusty i nieużywany.
3. Pracujemy na **swojej gałęzi** i edytujemy tylko **swój poziom**. Pliki `.uasset` i `.umap` są binarne, więc nie da się ich zmergować. Dwie osoby edytujące ten sam plik = konflikt.

### 3. Eksport modułów z Blendera
- Konwencja nazw: `SM_NazwaAssetu` (np. `SM_Wall_Straight`, `SM_Floor_2x2`). Taka sama nazwa obiektu w Blenderze i pliku `.fbx`.
- Przed eksportem: origin (pivot) w miejscu przyciągania do siatki (zwykle dolny róg albo środek podstawy), **Ctrl+A → All Transforms**, wymiary w metrach i zgodne z siatką.
- Skrypt robi to automatycznie (zmienia nazwy na `SM_…`, eksportuje każdy obiekt osobno z pivotem w originie):
  - w Blenderze: zakładka *Scripting* → *Open* `Tools/export_fbx_ue5.py` → *Run Script* (zaznaczone obiekty, a jeśli nic nie zaznaczono – wszystkie widoczne);
  - albo w terminalu:
    ```sh
    /Applications/Blender.app/Contents/MacOS/Blender moj_plik.blend --background \
        --python Tools/export_fbx_ue5.py -- FBX
    ```
  Pliki `.fbx` lądują w folderze `FBX/` obok pliku `.blend` (albo w folderze podanym po `--`).

### 4. Import do UE5
1. W *Content Browser* utwórz folder `Content/Models` (podfolder na osobę, np. `Content/Models/Oliwia`, żeby się nie nadpisywać).
2. Przeciągnij pliki `.fbx` → w oknie importu zostaw domyślne ustawienia (*Import Uniform Scale 1.0*, wyłączone *Combine Meshes*).
3. *File → Save All*, zamknij UE, `sh Tools/check_repo.sh`, commit, push, merge do `main`.

### 5. Test greyboxa
Na swoim poziomie złóż prostą scenę z modułów (włączony snapping siatki, np. 50 lub 100 cm) i sprawdź, czy pivoty są w dobrych miejscach i czy moduły do siebie pasują. Potem commit i push.
