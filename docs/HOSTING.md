# Hosting on GitHub Pages

GitHub Pages hosts a web page straight from a repository, for free. You don't need the command line.

## First-time setup

1. **Create a GitHub account** at <https://github.com/signup>. In **Settings, then Emails**, tick **Keep my email addresses private** so your address isn't shown on anything you publish.
2. **Create a repository.** Click the **+** at the top right, then **New repository**. Name it `life-in-weeks` (or anything you like), choose **Public**, and tick **Add a README file**. Free accounts need a public repository to use Pages.
3. **Upload the files.** In the new repository, choose **Add file, then Upload files**. Drag in everything from this project (the files and folders, including `index.html`, `README.md`, `LICENSE`, `sample`, `tools` and `docs`). Add a short message such as "First version" and press **Commit changes**.
4. **Turn on Pages.** Go to **Settings, then Pages**. Under **Build and deployment**, set **Source** to **Deploy from a branch**. Choose branch **main** and folder **/ (root)**, then **Save**.
5. **Wait a minute or two**, then refresh the Pages settings. Your address appears at the top:
   `https://brianfstephens.github.io/life-in-weeks/`

## Uploading a new version

This is where GitHub shines. Every upload is saved as a **commit**, so you keep the full history and can always go back.

1. Open the repository and choose **Add file, then Upload files**.
2. Drag in the new file with the **same name** (for example `index.html`). It replaces the old one.
3. Write a short message such as "Added 2027 trips" and press **Commit changes**.
4. Pages rebuilds automatically, usually within a minute. Refresh the page, and press Ctrl+F5 (Cmd+Shift+R on a Mac) if you still see the old version.

To look at or restore an older version, open the file, click **History**, pick the commit and choose **View file**. You can copy its contents back into a new commit.

### Marking a release (optional)

Releases give a version number you can point to. On the repository's main page choose **Create a new release**, type a tag such as `v1.1.0`, give it a title and press **Publish release**. Update `CHANGELOG.md` at the same time.

## Using git instead (optional)

If you're comfortable with a terminal:

```
git clone https://github.com/brianfstephens/life-in-weeks.git
cd life-in-weeks
# edit files, then:
git add -A
git commit -m "Describe what changed"
git push
```

Set your commit name and email so your real address isn't recorded:

```
git config user.name "Your Name"
git config user.email "YOUR-ID+brianfstephens@users.noreply.github.com"
```

(Your exact no-reply address is shown under **Settings, then Emails**.)

## Link previews on social media

When you paste your page's address into Facebook, LinkedIn or a messaging app, the preview card (title, description and picture) comes from tags in `index.html` and the image `docs/og-image.png`. Both are already set up for `https://brianfstephens.github.io/life-in-weeks/`.

- Social sites remember old previews. If you change the image or the wording and the old card still shows, ask the site to refresh it with Facebook's **Sharing Debugger** or LinkedIn's **Post Inspector** (search for either name).
- On the repository itself, **Settings, then General, then Social preview** lets you upload the same image, so links to the GitHub repository get a picture too.
- Pages you download from the app (your own diary) deliberately **don't** carry these tags, so they don't borrow the demo's preview.

## Your own diary versus the sample

This repository shows fictional sample data, so it's safe to make public.

- **Do not upload your real diary page, your calendar export or your secret calendar address to a public repository.** Anything in a public repository can be read by anyone, including past versions.
- To share your real diary with friends, download your shareable page and send them the file, or host that single file somewhere with access control. You can also use a **separate, private repository**, though GitHub Pages for private repositories needs a paid plan.
- The `.gitignore` in this repository already skips files named `my-*.ics`, `my-*.html` and anything in a `private/` folder. Use those names for your own files.

## Keeping a personal project separate from work

If you use GitHub for work, use a **separate personal account** for a personal project like this, with your own email. Don't create it inside a company organisation, and check your employer's policy if you're unsure.
