# Bhashini API Setup Instructions

## Quick Setup

To set up the Bhashini API for translation services, follow these steps:

### 1. Get Your API Credentials

1. Visit the [Bhashini API Documentation](https://dibdbhashini.gitbook.io/api-docs)
2. Create an account or sign in
3. Go to your dashboard
4. Look for "API Keys" or "Credentials" section
5. Generate a new API key and secret
6. Copy both values

### 2. Update Your Credentials

You have two options:

#### Option A: Use the Update Script (Recommended)
```bash
python update_credentials.py YOUR_API_KEY YOUR_SECRET
```

Example:
```bash
python update_credentials.py abc123def456 xyz789secret
```

#### Option B: Manual Update
Edit `test_bhashini.py` and replace:
- `YOUR_API_KEY_HERE` with your actual API key
- `YOUR_SECRET_HERE` with your actual secret

### 3. Test the Setup

Run the test script:
```bash
python test_bhashini.py
```

If successful, you should see a translated result instead of an error.

## Troubleshooting

### "Access token missing" Error
- Make sure you've entered the correct API key and secret
- Check that the credentials are valid and active
- Verify you're using the correct API endpoint

### "Translation failed" Error
- Check your internet connection
- Verify the API endpoint is accessible
- Make sure your API key has the necessary permissions

### Environment Variables
If you want to set environment variables manually:
```bash
set BHASHINI_API_KEY=your_actual_key
set BHASHINI_SECRET=your_actual_secret
```

## Files Modified

- `test_bhashini.py` - Test script with your credentials
- `app/services/bhashini_service.py` - Service with flexible authentication
- `update_credentials.py` - Helper script for easy setup

## Next Steps

Once the API is working:
1. The translation service will be available in your SARAL application
2. You can use it for translating text in your workflow
3. The service supports multiple authentication methods for flexibility
