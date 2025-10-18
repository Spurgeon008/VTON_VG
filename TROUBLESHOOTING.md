# Troubleshooting Guide

## "'NoneType' object is not subscriptable" Error

This error typically occurs when trying to access the video response before it's ready.

### What I've Fixed:

1. **Proper operation.done checking**: Changed from `while not operation.done:` to `while operation.done != True:` to handle `None` values correctly

2. **Response validation**: Added checks to ensure response exists before accessing it

3. **Better error logging**: Added detailed traceback logging to identify exact error location

### Current Code Pattern:

```python
# Correct polling pattern
while operation.done != True and poll_count < max_polls:
    time.sleep(10)
    operation = client.operations.get(operation)
    poll_count += 1

# Validate response exists
if not hasattr(operation, 'response') or operation.response is None:
    raise Exception("Operation completed but response is None")

# Access video safely
generated_video = operation.response.generated_videos[0]
client.files.download(file=generated_video.video)
generated_video.video.save(video_path)
```

## How to Debug

### 1. Check the Logs

```bash
# View recent logs
Get-Content app_debug.log -Tail 50

# Search for errors
Select-String -Path app_debug.log -Pattern "ERROR|Traceback" -Context 5
```

### 2. Test the API Directly

```bash
# Run the simple test
python test_veo_simple.py

# Run the structure inspection test
python test_api_structure.py
```

### 3. Check Job Status

If the Flask app is running, check job status:
```bash
python debug_current_job.py
```

## Common Issues

### Issue: Job disappears after app restart

**Cause**: Jobs are stored in memory, not persisted to disk

**Solution**: Don't restart the app while a video is generating. If you must restart:
1. Wait for current jobs to complete
2. Or implement job persistence (save to database/file)

### Issue: Operation polling never completes

**Cause**: Network issues or API problems

**Solution**:
1. Check internet connection
2. Verify API key is valid
3. Check API status at https://status.cloud.google.com/
4. Increase timeout if needed (currently 60 minutes)

### Issue: Video generation fails immediately

**Possible causes**:
1. Invalid API key
2. Image format not supported
3. Image too large (>20MB)
4. Prompt violates content policy

**Solution**:
1. Verify API key in .env
2. Check image format (PNG, JPG, GIF, WebP only)
3. Resize image if needed
4. Review prompt for policy violations

### Issue: "Operation completed but response is None"

**Cause**: API returned success but no video data

**Solution**:
1. This is rare - usually an API issue
2. Try again with a different prompt/image
3. Check API status
4. Contact Google support if persistent

## Testing Checklist

Before reporting an issue, try these steps:

- [ ] Run `python check_setup.py` - all checks pass?
- [ ] Run `python test_veo_simple.py` - generates video successfully?
- [ ] Check `app_debug.log` for error messages
- [ ] Verify API key is correct and active
- [ ] Test with a simple image and prompt
- [ ] Check internet connection
- [ ] Try a different browser (if web interface issue)

## Getting More Information

### Enable Verbose Logging

The app already has DEBUG logging enabled. To see more:

1. Check console output while app is running
2. Check `app_debug.log` file
3. Look for lines starting with `[Job job_xxx]`

### Inspect API Response

Run the structure inspection test:
```bash
python test_api_structure.py
```

This will show you exactly what the API returns at each step.

## Still Having Issues?

1. **Collect information**:
   - Full error message from logs
   - Steps to reproduce
   - Image used (if possible)
   - Prompt used

2. **Check these files**:
   - `app_debug.log` - Full application logs
   - Console output - Real-time debugging info

3. **Try the test scripts**:
   - `test_veo_simple.py` - Basic API test
   - `test_api_structure.py` - Detailed response inspection
   - `check_setup.py` - Verify configuration

## Known Limitations

1. **Job persistence**: Jobs are lost on app restart
2. **Concurrent jobs**: Multiple simultaneous generations may cause issues
3. **Large images**: Very large images may timeout
4. **Long prompts**: Prompts over 1024 characters are truncated

## API Documentation

Official Veo 3.1 docs: https://ai.google.dev/gemini-api/docs/video

Key sections:
- Image to video generation
- Handling asynchronous operations
- Error handling
