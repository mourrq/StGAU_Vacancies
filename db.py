import psycopg2
from psycopg2.extras import DictCursor
import os
os.environ["PGCLIENTENCODING"] = "utf-8"

def get_connection():
    try:
        conn = psycopg2.connect(
            host='62.122.241.213',
            port=5432,
            database='vacancies_db',
            user='postgres',
            password='1',
            connect_timeout=10,
            options='-c client_encoding=UTF8'
        )
        return conn
    except Exception as e:
        print(f'Connection error: {e}')
        raise

def get_candidates():
    conn = get_connection()
    cur = conn.cursor(cursor_factory=DictCursor)
    try:
        cur.execute('''
            SELECT 
                c.id,
                c.surname,
                c.name,
                c.fathers_name,
                c.email,
                c.phone,
                c.education,
                c.experience,
                v.position,
                c.created_at,
                EXTRACT(YEAR FROM age(c.birth_date)) AS age
            FROM candidates c
            LEFT JOIN vacancies v ON c.position_id = v.id
            ORDER BY c.created_at DESC
        ''')
        candidates = cur.fetchall()

        cur.execute('SELECT candidate_id, file_path FROM candidate_files')
        files_raw = cur.fetchall()

        files = {}
        for candidate_id, file_path in files_raw:
            if candidate_id not in files:
                files[candidate_id] = []
            files[candidate_id].append(file_path)

        return candidates, files
    finally:
        cur.close()
        conn.close()

def add_vacancy(position, requirements, responsibilities, salary_min=None, salary_max=None):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("""
            INSERT INTO vacancies (position, requirements, responsibilities, salary_min, salary_max, created_at)
            VALUES (%s, %s, %s, %s, %s, NOW())
        """, (position, requirements, responsibilities, salary_min, salary_max))
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        cur.close()
        conn.close()

def get_positions():
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute('SELECT DISTINCT position FROM vacancies ORDER BY position')
        positions = [row[0] for row in cur.fetchall() if row[0]]
        return positions
    finally:
        cur.close()
        conn.close()

def get_vacancies_for_status():
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("SELECT id, position FROM vacancies ORDER BY position")
        vacancies = cur.fetchall() 
        return vacancies
    finally:
        cur.close()
        conn.close()

def get_unique_statuses():
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("SELECT DISTINCT status FROM vacancies WHERE status IS NOT NULL ORDER BY status")
        statuses = [row[0] for row in cur.fetchall()]
        return statuses
    finally:
        cur.close()
        conn.close()

def update_vacancy_status(vacancy_id, new_status):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("UPDATE vacancies SET status = %s WHERE id = %s", (new_status, vacancy_id))
        conn.commit()
        return True
    except Exception as e:
        conn.rollback()
        print(f"Ошибка обновления статуса: {e}")
        return False
    finally:
        cur.close()
        conn.close()

def get_vacancies_for_status():
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("SELECT id, position FROM vacancies ORDER BY position")
        vacancies = cur.fetchall() 
        return vacancies
    finally:
        cur.close()
        conn.close()

def get_unique_statuses():
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("SELECT DISTINCT status FROM vacancies WHERE status IS NOT NULL ORDER BY status")
        statuses = [row[0] for row in cur.fetchall()]
        return statuses
    finally:
        cur.close()
        conn.close()

def update_vacancy_status(vacancy_id, new_status):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("UPDATE vacancies SET status = %s WHERE id = %s", (new_status, vacancy_id))
        conn.commit()
        return True
    except Exception as e:
        conn.rollback()
        print(f"Ошибка обновления статуса: {e}")
        return False
    finally:
        cur.close()
        conn.close()