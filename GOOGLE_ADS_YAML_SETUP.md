## Configuration: `google-ads.yaml` (Credentials)

This project uses the official **Google Ads API client library**, which reads credentials from a YAML file.

### Recommended approach (safe for GitHub)

1. Keep a **template** in the repository:
   - `google-ads.example.yaml` (committed)

2. Keep your **real credentials** only locally:
   - `google-ads.yaml` (DO NOT commit)

3. Add this to your `.gitignore`:
```gitignore
google-ads.yaml
```

---

### 1. Create your local `google-ads.yaml`

Copy the example file:

```bash
cp google-ads.example.yaml google-ads.yaml
```

**Windows (PowerShell):**
```powershell
Copy-Item google-ads.example.yaml google-ads.yaml
```

Then open `google-ads.yaml` and fill in your real values.

---

### 2. YAML structure

Your `google-ads.yaml` should look like this:

```yaml
developer_token: 'YOUR_DEVELOPER_TOKEN'
client_id: 'YOUR_OAUTH_CLIENT_ID'
client_secret: 'YOUR_OAUTH_CLIENT_SECRET'
refresh_token: 'YOUR_REFRESH_TOKEN'
login_customer_id: '123-456-7890'   # MCC 
use_proto_plus: True
```

Notes:
- Keep values in quotes.
- `login_customer_id` is typically your **MCC** ID.
- `use_proto_plus: True` is recommended.

---

### 3. Where to get each value

**developer_token**  
Google Ads → Tools & Settings → API Center → Developer token.

**client_id & client_secret**  
Google Cloud Console:
1. Create or select a project
2. Enable **Google Ads API**
3. Create an **OAuth Client ID** (Desktop App is sufficient)

**refresh_token**  
Generated once via the OAuth flow and reused.
Treat it like a password.

---

### 4. Security warning

Never commit real values for:
- developer_token
- client_secret
- refresh_token

If you accidentally commit them:
1. Revoke/rotate immediately
2. Rewrite Git history before making the repository public
