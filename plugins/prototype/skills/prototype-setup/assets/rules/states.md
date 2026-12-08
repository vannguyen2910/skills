# States
Applies when: you add or change anything a person can do.  
Why: happy-path-only prototypes accept empty input.

## Do
- Read `patterns/` first and build every state in the matching pattern.
- Cover empty, loading, error and success where they can happen.
- Keep what the person typed after an error.

## Don't
- Don't decide a `[to confirm]` silently: say what you chose.

## Check
- Every state was tried.
