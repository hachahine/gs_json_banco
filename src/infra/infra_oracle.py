import oracledb


def get_conn_sql(user, pwd, dsn):
    conn = oracledb.connect(user=user, password=pwd, dsn=dsn)
    return conn
