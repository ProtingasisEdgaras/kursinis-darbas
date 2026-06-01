# Smart To-Do List programa

## 1. Įvadas

### Kas tai yra?
Ši programa yra paprasta komandinės eilutės SMART TO DO LIST, kuriame galima pridėti, peržiūrėti, pažymėti kaip atliktą ir ištrinti užduotis. Kiekviena užduotis gali turėti prioritetą (aukštą, žemą arba neutralu) ir neprivalomą laiko terminą (deadline).

### Kaip paleisti?
1. Atsisiųsk visus failus į vieną aplanką ir paleisk main.py.
2. Atidaryk naują terminalą main.py kode ir spausk run python code.

### Kaip naudoti? (Labai paprasta)
Paleidus programą pasirodo meniu:
- `1` – pridėti užduotį (įvedi pavadinimą, prioritetą ir laiką iki kada atlikti darba (nebūtina)).
- `2` – peržiūrėti visas užduotis (parodo užduotį, jos būseną, prioritetą, laiką (jei įrašytas)).
- `3` – pažymėti užduotį kaip atliktą(Pasirinkt nr. užduoties).
- `4` – ištrinti užduotį(Pasirinkt nr. užduoties).
- `5` – išsaugoti į failą(išsaugo tarp failo).
- `6` – įkelti iš failo(iškelia iš failo, nors tai padaro auto).
- `7` – išeiti iš programos/kodo.

---

## 2. Analizė

### 4 OOP principai

**Abstrakcija**

Abstrakcija reiškia, kad apibrėžiame kaip objektas turi atrodyti, bet nesakome kaip tiksliai veikia. `Task` klasė yra abstrakti – joje nurodyta, kad kiekviena užduotis turi turėti `priority_label()` ir `color_code()` metodus, bet kaip jie veikia – sprendžia kiekviena subklasė atskirai.

```python
class Task(ABC):
    @abstractmethod
    def priority_label(self) -> str:
        pass

    @abstractmethod
    def color_code(self) -> str:
        pass
```

**Inkapsuliacija**

Inkapsuliacija reiškia, kad objekto vidiniai duomenys yra apsaugoti ir prieinama tik per specialius metodus. Visi `Task` atributai yra su `_` (pvz. `_title`, `_done`), o prieiga prie jų tik per `@property`. Pavyzdžiui, `title` setteris neleidžia įvesti tuščio pavadinimo.

```python
@title.setter
def title(self, value: str) -> None:
    if not value or not value.strip():
        raise ValueError("Title cannot be empty.")
    self._title = value.strip()
```

**Paveldėjimas**

Paveldėjimas leidžia kurti naujas klases remiantis esamomis. `HighPriorityTask`, `LowPriorityTask` ir `NormalTask` visos paveldi iš `Task` – gauna visus jos metodus ir tik prideda savo spalvą ir prioriteto etiketę.

```python
class HighPriorityTask(Task):
    def priority_label(self) -> str:
        return "HIGH"

    def color_code(self) -> str:
        return "\033[91m"
```

**Polimorfizmas**

Polimorfizmas reiškia, kad tas pats metodas elgiasi skirtingai priklausomai nuo objekto tipo. `__str__()` metodas `Task` klasėje kviečia `priority_label()` ir `color_code()` – kiekviena subklasė grąžina savo reikšmes, todėl kiekviena užduotis atrodys kitaip ekrane.

```python
def __str__(self) -> str:
    color = self.color_code()
    return f"{color}{self.priority_label()} | {self._title}"
```

---

### Design Pattern – Factory Method

Pasirinkau **Factory Method** šabloną. Jis tinkamas nes programa turi kelis skirtingus užduočių tipus (High, Low, Normal) ir reikia vienos vietos kur kuriami visi objektai. Naudojant Factory, jei ateityje norėčiau pridėti naują tipą – tereikia pakeisti tik `TaskFactory`, o ne visą kodą. Kitas tinkamas būtų Singleton, kuris irgi panaudotas `TaskManager` klasėje – užtikrina, kad egzistuoja tik vienas užduočių tvarkyklės objektas.

```python
class TaskFactory:
    @classmethod
    def create_task(cls, priority: str, title: str, deadline: str = "") -> Task:
        task_class = cls._task_types[priority]
        return task_class(title=title, deadline=deadline)
```

---

### Kompozicija ir Agregacija

**Kompozicija** – `TaskManager` priklauso užduočių sąrašas `_tasks`. Kai `TaskManager` sunaikinamas, visos užduotys sunaikinamos kartu su juo.

**Agregacija** – `TaskManager` naudoja `FileHandler` objektą, kuris yra perduodamas iš išorės. `FileHandler` gali egzistuoti nepriklausomai – galima lengvai pakeisti į kitą (pvz. `DatabaseHandler`) nekeičiant `TaskManager` kodo.

```python
def __init__(self, file_handler: Optional[FileHandler] = None):
    self._tasks: List[Task] = []       
    self._file_handler = file_handler 
```

---

### Failų skaitymas ir rašymas

Programa saugo užduotis į CSV failą (`tasks.csv`). `FileHandler` klasė atlieka išsaugojimą ir įkėlimą. Kiekviena užduotis išsaugoma kaip eilutė su tipą, pavadinimu, terminu ir būsena.

---

### Testavimas

Parašyti 22 unit testai naudojant `unittest` biblioteką. Testuojamos visos pagrindinės klasės: `Task`, `TaskFactory`, `FileHandler` ir `TaskManager`.

```
Ran 22 tests in 0.004s
OK
```

---

## 3. Rezultatai, išvados, iššūkiai

- Programa veikia kaip pilnavertis Smart to do sąrašas su prioritetais ir baigimo terminais.
- Visi 4 OOP principai realizuoti ir matomi kode.
- Naudojami du design patternai: Factory Method ir Singleton.
- Duomenys išsaugomi CSV faile ir įkeliami kitą kartą paleidus programą.
- Visi 22 testai praeina be problemų.
- Nelengva buvo sumąstyti kaip visą tai įvykdyti.

**Kaip būtų galima praplėsti:**
- Naudoti duomenų bazę vietoje CSV (greitesnis, saugesnis, galima rūšiuoti)
- Pridėti priminimus apie artėjančius terminus (naudinga)
- Leisti rūšiuoti užduotis pagal prioritetą ar terminą (tai irgi reikalauja duomenų bazės)

