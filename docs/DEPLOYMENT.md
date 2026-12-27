# Deploy the Atlas on Streamlit Community Cloud

The GitHub repository is populated with the application and CSV datasets. Deployment still requires you to sign in to Streamlit Community Cloud and authorise access to your GitHub repository.

1. Open https://share.streamlit.io/ and sign in with GitHub.
2. Choose **Create app** (or **New app**).
3. Select repository: `83anwesha/india-state-ai-policy-atlas`.
4. Select branch: `main`.
5. Set **Main file path** to `app/main.py`.
6. Select **Deploy**.

The app installs dependencies from `requirements.txt`. The first deployment may take a few minutes.

## If deployment fails

- Open **Manage app → Logs** and copy the first traceback/error.
- Check that the app file path is exactly `app/main.py`.
- Check that the repository's `data/` directory contains the four CSV files.
- If the map cannot load, the app should still let visitors explore states using the selector; the boundary file is fetched from a public GitHub repository at runtime.

## After deployment

Open the public app URL and test:
- India map and state selector;
- at least one state profile (Odisha);
- policy comparison;
- document inventory and CSV download;
- methodology page.

The deployed site is a public beta. Please retain the provisional-score and English-language coverage caveats when sharing it.
