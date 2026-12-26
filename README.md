# SecDevOps Gate Storefront

This repository contains a static storefront for the SecDevOps Pre-Push Gate & Vault Kit.

The page is not the kit implementation. The historical kit archive was removed from the repository and is available only through the product page. This repository does not include:

- a reproducible build
- the kit source
- CI or deployment configuration
- tests or example trading policies
- live TopstepX or ProjectX integration

## Preview

```sh
python3 -m http.server 8000
```

Open `http://127.0.0.1:8000/index.html`.

## Validate

```sh
python3 -m unittest discover -s tests -v
```
