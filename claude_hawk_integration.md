# Claude-Hawk Integration

## Automatic Code Review Workflow

### When Claude Completes Code:
1. Claude finishes code changes
2. Auto-submits to Hawk for review
3. Hawk reviews within 5 minutes
4. If approved → Claude proceeds to deploy
5. If rejected → Claude fixes issues → re-submit

### Implementation

Add to Claude's workflow:
```javascript
// After Claude completes code changes
async function submitToHawk(codeChanges) {
  const review = await hawk.review({
    code: codeChanges,
    criteria: ['functionality', 'security', 'performance', 'readability']
  });
  
  if (review.status === 'approved') {
    return { proceed: true };
  } else {
    return { 
      proceed: false, 
      issues: review.issues,
      recommendations: review.recommendations 
    };
  }
}
```

### Hawk Review Checklist
- [ ] Code works as intended
- [ ] No syntax errors
- [ ] No obvious bugs
- [ ] Proper error handling
- [ ] Security best practices
- [ ] Performance considerations
- [ ] Code readability
- [ ] Consistent style

### Dashboard Integration
Hawk appears on:
- ✅ Agents page (after login)
- ✅ Skills page
- ✅ Code Review section

### Next Steps
1. Test Hawk review workflow
2. Fine-tune review criteria
3. Monitor review quality
