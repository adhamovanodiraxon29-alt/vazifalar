import sqlite3
from datetime import datetime

DB_NOMI = "vazifalar.db"


def bazani_tayyorla(conn):
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS vazifalar (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            fan       TEXT NOT NULL,
            vazifa    TEXT NOT NULL,
            muddat    TEXT,
            bajarildi INTEGER NOT NULL DEFAULT 0
        )
        """
    )
    conn.commit()


def muddat_kiritish():
    while True:
        matn = input("Muddat (YYYY-MM-DD, bo'sh qoldirish mumkin): ").strip()
        if not matn:
            return None
        try:
            datetime.strptime(matn, "%Y-%m-%d")
            return matn
        except ValueError:
            print("Xato format! Masalan: 2026-12-25")


def son_kiritish(savol):
    try:
        return int(input(savol).strip())
    except ValueError:
        print("Iltimos, butun son kiriting.")
        return None


def qoshish(conn):
    fan = input("Fan: ").strip()
    vazifa = input("Vazifa: ").strip()
    if not fan or not vazifa:
        print("Fan va vazifa bo'sh bo'lishi mumkin emas.")
        return
    muddat = muddat_kiritish()
    conn.execute(
        "INSERT INTO vazifalar (fan, vazifa, muddat) VALUES (?, ?, ?)",
        (fan, vazifa, muddat),
    )
    conn.commit()
    print("Vazifa qo'shildi.")


def royxat(conn):
    qatorlar = conn.execute(
        "SELECT id, fan, vazifa, muddat, bajarildi FROM vazifalar "
        "ORDER BY bajarildi, muddat IS NULL, muddat"
    ).fetchall()
    if not qatorlar:
        print("Vazifalar ro'yxati bo'sh.")
        return
    print(f"\n{'ID':<4} {'Holat':<6} {'Fan':<15} {'Vazifa':<30} {'Muddat':<10}")
    print("-" * 70)
    for id_, fan, vazifa, muddat, bajarildi in qatorlar:
        holat = "[x]" if bajarildi else "[ ]"
        print(f"{id_:<4} {holat:<6} {fan:<15} {vazifa:<30} {muddat or '-':<10}")


def bajarildi_deb_belgilash(conn):d
    royxat(conn)
    id_ = son_kiritish("Bajarilgan vazifa ID raqami: ")
    if id_ is None:
        return
    kursor = conn.execute("UPDATE vazifalar SET bajarildi = 1 WHERE id = ?", (id_,))
    conn.commit()
    print("Belgilandi." if kursor.rowcount else "Bunday ID topilmadi.")


def ochirish(conn):
    royxat(conn)
    id_ = son_kiritish("O'chiriladigan vazifa ID raqami: ")
    if id_ is None:
        return
    kursor = conn.execute("DELETE FROM vazifalar WHERE id = ?", (id_,))
    conn.commit()
    print("O'chirildi." if kursor.rowcount else "Bunday ID topilmadi.")


def main():
    conn = sqlite3.connect(DB_NOMI)
    bazani_tayyorla(conn)

    while True:
        print(
            "\n=== VAZIFALAR MENEJERI ===\n"
            "1. Vazifa qo'shish\n"
            "2. Ro'yxatni ko'rish\n"
            "3. Bajarildi deb belgilash\n"
            "4. Vazifani o'chirish\n"
            "5. Chiqish"
        )
        tanlov = input("Tanlang (1-5): ").strip()

        if tanlov == "1":
            qoshish(conn)
        elif tanlov == "2":
            royxat(conn)
        elif tanlov == "3":
            bajarildi_deb_belgilash(conn)
        elif tanlov == "4":
            ochirish(conn)
        elif tanlov == "5":
            print("Xayr!")
            break
        else:
            print("Noto'g'ri tanlov, 1 dan 5 gacha son kiriting.")

    conn.close()


if __name__ == "__main__":
    main()