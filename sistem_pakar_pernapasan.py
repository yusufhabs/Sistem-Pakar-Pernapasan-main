import collections
import collections.abc

collections.Mapping = collections.abc.Mapping
collections.Iterable = collections.abc.Iterable
collections.MutableMapping = collections.abc.MutableMapping
collections.Callable = collections.abc.Callable

from experta import *

class GejalaPasien(Fact):
    """Menyimpan fakta gejala dari pengguna."""
    pass

class DiagnosisPernapasan(KnowledgeEngine):
    
    # Rule 1: COVID-19 (Prioritas 3)
    @Rule(AND(Fact(demam='y'), 
              Fact(batuk_kering='y'), 
              Fact(anosmia='y'), 
              Fact(sesak='y')), salience=3)
    def diagnosis_covid(self):
        self.hasil("COVID-19", "Segera lakukan isolasi mandiri dan hubungi fasilitas kesehatan untuk tes Swab/PCR.")

    # Rule 2: BRONKITIS (Prioritas 2) 
    @Rule(AND(Fact(batuk_dahak='y'), 
              Fact(sakit_dada='y'), 
              Fact(lelah='y')), salience=2)
    def diagnosis_bronkitis(self):
        self.hasil("Bronkitis", "Hindari paparan asap rokok/polusi dan konsultasikan ke dokter spesialis paru.")

    # Rule 3: FLU BIASA (Prioritas 1) 
    @Rule(AND(Fact(demam='y'),
              Fact(bersin='y'), 
              Fact(tersumbat='y')), salience=1)
    def diagnosis_flu(self):
        self.hasil("Flu Biasa (Influenza)", "Istirahat yang cukup, konsumsi vitamin C, dan minum banyak air hangat.")

    # Rule 4: Gejala Tidak Dikenal (Prioritas 0) 
    @Rule(salience=0)
    def diagnosis_unknown(self):
        print("\n" + "="*50)
        print("Diagnosis: Gejala tidak cukup spesifik untuk diagnosis tertentu.")
        print("Saran    : Jaga daya tahan tubuh dan periksakan diri jika gejala memburuk.")
        print("="*50)

    def hasil(self, penyakit, saran):
        print("\n" + "="*50)
        print(f"Diagnosis: Kemungkinan besar Anda terkena {penyakit}")
        print(f"Saran    : {saran}")
        print("="*50)
        self.halt()

def mulai_konsultasi():
    print("--- Sistem Pakar Diagnosis Awal Pernapasan ---")
    print("Jawab dengan 'y' (ya) atau 'n' (tidak)\n")
    
    data = {
        "demam": input("Apakah Anda mengalami demam? (y/n): ").strip().lower(),
        "batuk_kering": input("Apakah Anda batuk kering? (y/n): ").strip().lower(),
        "batuk_dahak": input("Apakah Anda batuk berdahak? (y/n): ").strip().lower(),
        "anosmia": input("Apakah kehilangan indera penciuman? (y/n): ").strip().lower(),
        "sesak": input("Apakah Anda sesak napas? (y/n): ").strip().lower(),
        "bersin": input("Apakah Anda sering bersin? (y/n): ").strip().lower(),
        "tersumbat": input("Apakah hidung tersumbat? (y/n): ").strip().lower(),
        "sakit_dada": input("Apakah dada terasa sakit saat bernapas? (y/n): ").strip().lower(),
        "lelah": input("Apakah Anda merasa sangat lelah? (y/n): ").strip().lower()
    }

    engine = DiagnosisPernapasan()
    engine.reset()
    engine.declare(Fact(**data)) 
    engine.run()

if __name__ == "__main__":
    mulai_konsultasi()