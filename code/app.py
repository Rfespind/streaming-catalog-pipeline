import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Streaming Catalog Comparison", layout="wide")


@st.cache_data
def load_data():
    """Read the pipeline's output once; Streamlit caches it between reruns."""
    catalog = pd.read_csv("cache/catalog.csv")
    genres = pd.read_csv("cache/catalog_genres.csv")
    return catalog, genres


catalog, genres = load_data()

st.title("How does Paramount+ stack up?")
st.caption("Top ~500 most popular titles per service on TMDB (US)")

all_services = sorted(catalog["provider_name"].unique())
services = st.sidebar.multiselect("Services", all_services, default=all_services)
media = st.sidebar.radio("Type", ["All", "movie", "tv"])

df = catalog[catalog["provider_name"].isin(services)]
g = genres[genres["provider_name"].isin(services)]
if media != "All":
    df = df[df["media_type"] == media]
    g = g[g["media_type"] == media]

if df.empty:
    st.warning("No titles match these filters.")
    st.stop()

c1, c2, c3 = st.columns(3)
c1.metric("Titles", f"{len(df):,}")
c2.metric("Avg rating", round(df["vote_average"].mean(), 2))
c3.metric("Genres", g["genre"].nunique())

genre_share = g.groupby(["provider_name", "genre"]).size().reset_index(name="count")
genre_share["share"] = genre_share["count"] / genre_share.groupby("provider_name")["count"].transform("sum")
fig1 = px.bar(genre_share, x="genre", y="share", color="provider_name", barmode="group",
              title="Genre mix by service (share of each catalog)")
fig1.update_yaxes(tickformat=".0%")
st.plotly_chart(fig1, use_container_width=True)

left, right = st.columns(2)
with left:
    fig2 = px.box(df, x="provider_name", y="vote_average", title="Rating distribution")
    st.plotly_chart(fig2, use_container_width=True)
with right:
    fig3 = px.histogram(df, x="provider_name", color="era", barnorm="percent",
                        category_orders={"era": ["Pre-2000", "2000s", "2010s", "2020s"]},
                        title="Catalog age by service (%)")
    st.plotly_chart(fig3, use_container_width=True)

st.subheader("Browse titles")
st.dataframe(
    df[["title", "provider_name", "media_type", "release_year", "vote_average", "era", "rating_bucket"]]
    .sort_values("vote_average", ascending=False),
    use_container_width=True,
)

st.caption("This product uses the TMDB API but is not endorsed or certified by TMDB.")