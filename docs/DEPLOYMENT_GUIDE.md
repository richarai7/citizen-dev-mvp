# Azure Deployment Guide

This guide explains how to deploy the Function App to Azure and enable the CI/CD pipeline.

---

## Why Deploy Job is Disabled

The deploy job in `.github/workflows/ci.yml` is currently **disabled** (`if: false`) because:
- ❌ Azure resources not created yet
- ❌ GitHub secrets not configured
- ❌ Service Principal not set up

**Status**: Tests pass ✅, Deploy disabled ⏸️ (by design)

---

## When You're Ready to Deploy

Follow these steps to enable Azure deployment:

### Step 1: Create Azure Resources (Azure Portal)

1. **Create Resource Group**
   - Name: `rg-citizen-dev-mvp`
   - Region: Choose closest to you (e.g., East US)

2. **Create Storage Account**
   - Name: `stcitizenmvp` (must be globally unique)
   - Performance: Standard
   - Redundancy: LRS (cheapest for dev)

3. **Create Function App**
   - Name: `func-citizen-dev-mvp` (must be globally unique)
   - Publish: Code
   - Runtime: Python
   - Version: 3.11
   - Region: Same as resource group
   - Storage: Use the storage account created above
   - Operating System: Linux
   - Plan: Consumption (pay per use)

4. **Create Application Insights** (optional but recommended)
   - Name: `appi-citizen-dev-mvp`
   - Link to Function App

**Note the Function App name** - you'll need it later!

---

### Step 2: Create Service Principal (Azure CLI)

Open Azure Cloud Shell or local terminal with Azure CLI:

```bash
# Login to Azure
az login

# Create Service Principal with Contributor role
az ad sp create-for-rbac --name "github-citizen-dev-mvp" \
  --role contributor \
  --scopes /subscriptions/{SUBSCRIPTION_ID}/resourceGroups/rg-citizen-dev-mvp \
  --sdk-auth
```

**Replace `{SUBSCRIPTION_ID}`** with your Azure subscription ID.

This command will output JSON like:
```json
{
  "clientId": "xxxxx-xxxxx-xxxxx",
  "clientSecret": "xxxxx-xxxxx-xxxxx",
  "subscriptionId": "xxxxx-xxxxx-xxxxx",
  "tenantId": "xxxxx-xxxxx-xxxxx",
  ...
}
```

**Copy this entire JSON output** - you'll need it for GitHub secrets.

---

### Step 3: Configure GitHub Secrets

1. Go to your GitHub repository: https://github.com/richarai7/citizen-dev-mvp

2. Click **Settings** → **Secrets and variables** → **Actions**

3. Click **New repository secret**

4. Add secret:
   - **Name**: `AZURE_CREDENTIALS`
   - **Value**: Paste the entire JSON output from Step 2
   - Click **Add secret**

---

### Step 4: Update Workflow File

Edit `.github/workflows/ci.yml`:

**Change this line**:
```yaml
if: false  # Disabled until Azure resources are created
```

**To**:
```yaml
if: github.ref == 'refs/heads/main'  # Deploy on push to main
```

**And update the app name**:
```yaml
app-name: 'YOUR_FUNCTION_APP_NAME'  # Replace with your Function App name from Step 1
```

**To** (example):
```yaml
app-name: 'func-citizen-dev-mvp'  # Your actual Function App name
```

---

### Step 5: Commit and Push

```powershell
cd "c:/Users/rrai3/Documents/Citizen Dev MVP"
git add .github/workflows/ci.yml
git commit -m "Enable Azure deployment with Function App name"
git push
```

The deploy job will now run automatically on push to `main`!

---

## Verify Deployment

### Check GitHub Actions
1. Go to https://github.com/richarai7/citizen-dev-mvp/actions
2. Click the latest workflow run
3. You should see:
   - ✅ Test job (green checkmark)
   - ✅ Deploy job (green checkmark)

### Check Azure
1. Go to Azure Portal → Your Function App
2. Click **Functions** → You should see all 8 functions listed
3. Click any function → **Get Function URL**
4. Test in browser or Postman

### Test Live Endpoint
```powershell
# Test hello function (replace with your Function App name)
Invoke-RestMethod -Uri "https://func-citizen-dev-mvp.azurewebsites.net/api/hello"
```

---

## Cost Estimate

### Consumption Plan (Pay-per-use)
- **Free tier**: First 1 million executions/month free
- **After free tier**: $0.20 per million executions
- **Storage**: ~$0.02/GB/month

### Expected Monthly Cost (Light Usage)
- Function executions: **Free** (under 1M)
- Storage Account: **~$1**
- Application Insights: **~$2**

**Total: ~$3/month** for development/testing usage

For Ray's typical usage (processing a few CSVs daily):
- ~100 executions/day × 30 days = **3,000 executions/month**
- **Well within free tier = $0** for functions
- Total cost: **~$3/month** (storage + monitoring only)

---

## Troubleshooting

### Deploy Job Fails with "Login failed"
- ✅ Check `AZURE_CREDENTIALS` secret is set correctly
- ✅ Verify Service Principal has Contributor role
- ✅ Ensure subscription ID is correct

### Functions Don't Appear in Azure
- ✅ Check Function App is running (not stopped)
- ✅ Verify Python version matches (3.11)
- ✅ Check deployment logs in Azure Portal

### Functions Return 500 Error
- ✅ Check Application Insights logs
- ✅ Verify `requirements.txt` packages installed
- ✅ Check function code for errors

---

## Monitoring & Logs

### Application Insights (Recommended)
1. Azure Portal → Function App → Application Insights
2. Click **Logs**
3. Query recent requests:
   ```kusto
   requests
   | where timestamp > ago(1h)
   | order by timestamp desc
   ```

### Live Metrics
- Real-time monitoring
- See requests as they happen
- Useful for debugging

### Log Stream
- Azure Portal → Function App → Log stream
- Shows live logs from functions

---

## Rollback if Needed

If deployment breaks something:

```bash
# Via Azure Portal
1. Go to Function App → Deployment Center
2. Click "Deployments" tab
3. Select previous successful deployment
4. Click "Redeploy"

# Via GitHub
1. Revert the commit that caused issues
2. Push to main - auto-deploys previous version
```

---

## Security Best Practices

### Before Production:

1. **Enable Authentication**
   ```bash
   # Require Azure AD authentication
   az functionapp auth update --name func-citizen-dev-mvp \
     --resource-group rg-citizen-dev-mvp \
     --enabled true --action LoginWithAzureActiveDirectory
   ```

2. **Add API Keys** (simpler option)
   - Azure Portal → Function App → Functions → App keys
   - Create new key
   - Clients must include key in requests: `?code=YOUR_KEY`

3. **Enable CORS** (if calling from browser)
   - Azure Portal → Function App → CORS
   - Add allowed origins

4. **Set Up Alerts**
   - Monitor failures, slow responses
   - Send email/Teams notifications

---

## Next Steps After Deployment

1. ✅ **Test all 8 functions** in Azure
2. ✅ **Share Function URLs** with Ray
3. ✅ **Set up monitoring** alerts
4. ✅ **Create documentation** for production URLs
5. ✅ **Add authentication** before wider rollout

---

## Current Status

**Local Development**: ✅ Working
**GitHub CI (Tests)**: ✅ Passing
**GitHub CD (Deploy)**: ⏸️ Disabled (waiting for Azure setup)

**To Enable Deployment**: Follow Steps 1-5 above

---

## Questions?

**Q: Do I need to deploy to Azure now?**
A: No! The prototype works perfectly locally. Deploy when you're ready to show it to Ray or the team.

**Q: Will this cost money?**
A: ~$3/month for development. Free tier covers light usage.

**Q: Can I delete and recreate resources?**
A: Yes! Everything is in code, easy to redeploy.

**Q: What if I don't want to deploy?**
A: That's fine! Keep it local for now. The deploy job is disabled and won't cause errors.

---

## Summary

✅ **Current**: Tests run automatically, deploy disabled
✅ **When Ready**: Follow 5 steps above to enable Azure deployment
✅ **Cost**: ~$3/month for dev/test
✅ **Time**: ~30 minutes to set up Azure resources and configure

The prototype is **complete and working** - deployment is optional for now!
