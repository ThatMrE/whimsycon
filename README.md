# WhimsyCon 2026

WhimsyCon is a weekend festival of magnificent weirdness at Frontier Tower in San Francisco, coming in 2026. It is a gathering for the city's fire artists, drag performers, bicycle anarchists, muralists, clowns, and everyone else who keeps San Francisco strange — costume parades, a clown academy, fire art after dark, and a schedule that treats chaos as the point.

**Live site:** https://whimsyconsf.netlify.app/

## Preview locally

The site is static HTML in `website/`. No install or build step is required.

```bash
python3 -m http.server 8080 --directory website
```

Open http://localhost:8080.

The signup form is a [Netlify Form](https://docs.netlify.com/manage/forms/setup/). Submissions are collected on the deployed site, not by the local preview server.
