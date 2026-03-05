from database import get_db


def validate_license(license_key, device_id):

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM licenses WHERE license_key=?",
        (license_key,)
    )

    row = cursor.fetchone()

    if not row:
        return False

    # si ya fue usada
    if row["used"] == 1:
        return False

    # primer dispositivo que usa la licencia
    if row["device_id"] is None:

        cursor.execute(
            "UPDATE licenses SET device_id=? WHERE license_key=?",
            (device_id, license_key)
        )

        conn.commit()
        return True

    # si otro dispositivo intenta usarla
    if row["device_id"] != device_id:
        return False

    return True


def consume_license(license_key):

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE licenses SET used=1 WHERE license_key=?",
        (license_key,)
    )

    conn.commit()