# Code Review & Validation Workflow

## Before ANY Deployment:

### Step 1: Code Review Agent (Hawk) Checks:
- [ ] Syntax validation (no JS errors)
- [ ] Logic review (does code make sense)
- [ ] Security check (no vulnerabilities)
- [ ] Performance check (no inefficient loops)

### Step 2: Visual Testing Checklist:
- [ ] Load the page in browser
- [ ] Check console for errors
- [ ] Verify layout displays correctly
- [ ] Test interactive elements
- [ ] Check responsive behavior

### Step 3: User Approval:
- [ ] Show screenshot/demo to Alex
- [ ] Get explicit approval
- [ ] Document any issues

### Step 4: Deploy Only After:
- Code review passed
- Visual testing passed  
- User approved

## Current Priority:
1. Fix the broken project view layout
2. Test visually before deploying
3. Get Alex approval
4. Then deploy

## Validation Agent Role:
- Reviews all code changes
- Tests in browser before deployment
- Reports issues back
- Only deploys when approved
