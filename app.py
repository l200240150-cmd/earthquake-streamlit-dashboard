import streamlit as st
import pandas as pd
import psycopg2

st.set_page_config(page_title="Earthquake Monitoring Dashboard", layout="wide")

st.title("Global Earthquake Monitoring Dashboard")
st.write("Aplikasi berhasil terhubung dan berjalan di Streamlit Community Cloud.")

def get_connection():
    db = st.secrets["database"]
    return psycopg2.connect(
        host = "aws-1-eu-west-2.pooler.supabase.com"
port = 5432
user = "postgres.orlptiuggygceqyncacb"
password = "dewihandayani"
dbname = "postgres",
        dbname=db["dbname"],
    )

try:
    conn = get_connection()
    st.success("Koneksi ke database Supabase berhasil!")

    tables_df = pd.read_sql(
        """
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = 'public'
        ORDER BY table_name;
        """,
        conn,
    )

    if not tables_df.empty:
        selected_table = st.selectbox("Pilih tabel untuk ditampilkan:", tables_df["table_name"])
        df = pd.read_sql(f'SELECT * FROM "{selected_table}" LIMIT 100;', conn)
        st.metric("Jumlah Baris Ditampilkan", len(df))
        st.dataframe(df, use_container_width=True)
    else:
        st.warning("Belum ada tabel di schema 'public' pada database Supabase Anda.")

    conn.close()

except Exception as e:
    st.error("Gagal memuat data dari Supabase.")
    st.code(str(e))
