"""Aide à l'installation de l'application Streamlit sur téléphone."""
import streamlit as st
import streamlit.components.v1 as components


def render_mobile_install():
    """Ajoute les métadonnées PWA et les instructions pour Android et iOS."""
    with st.expander("📲 Installer sur mon téléphone"):
        st.markdown(
            "**Android** — ouvrez cette application dans Chrome, puis touchez "
            "**⋮ → Installer l’application** (ou **Ajouter à l’écran d’accueil**). "
            "Si le bouton d’installation apparaît en bas de l’écran, touchez-le."
        )
        st.markdown(
            "**iPhone / iPad** — ouvrez l’application dans Safari, touchez "
            "**Partager** (le carré avec la flèche), puis **Sur l’écran d’accueil** "
            "et **Ajouter**."
        )
        st.caption("Une connexion Internet reste nécessaire pour utiliser les cours.")

    # Streamlit ne propose pas de réglage pour ajouter ces éléments au <head>.
    # Ce composant same-origin configure le manifeste et le bouton Chromium.
    html = """<script>
        (() => {
          try {
            const doc = window.parent.document;
            const head = doc.head;
            if (!head || head.querySelector('link[rel="manifest"][data-brvm-pwa]')) return;
            const addLink = (rel, href, extra = {}) => {
              const node = doc.createElement('link');
              node.rel = rel;
              node.href = href;
              Object.entries(extra).forEach(([key, value]) => node.setAttribute(key, value));
              node.dataset.brvmPwa = 'true';
              head.appendChild(node);
            };
            const base = new URL('/app/static/', window.parent.location.origin);
            addLink('manifest', new URL('manifest.webmanifest', base).href);
            addLink('apple-touch-icon', new URL('icon-192.png', base).href, {sizes: '192x192'});
            const theme = doc.createElement('meta');
            theme.name = 'theme-color'; theme.content = '#124b78'; theme.dataset.brvmPwa = 'true';
            head.appendChild(theme);
            const capable = doc.createElement('meta');
            capable.name = 'apple-mobile-web-app-capable'; capable.content = 'yes'; capable.dataset.brvmPwa = 'true';
            head.appendChild(capable);
            const title = doc.createElement('meta');
            title.name = 'apple-mobile-web-app-title'; title.content = 'Professeur BRVM'; title.dataset.brvmPwa = 'true';
            head.appendChild(title);

            const installButton = doc.createElement('button');
            installButton.type = 'button';
            installButton.textContent = '＋ Installer l’application';
            installButton.setAttribute('aria-label', 'Installer Professeur de bourse BRVM');
            Object.assign(installButton.style, {
              display: 'none', position: 'fixed', right: '16px', bottom: '16px', zIndex: '2147483000',
              border: '0', borderRadius: '999px', padding: '13px 18px', background: '#124b78',
              color: '#fff', font: '600 15px system-ui, sans-serif', boxShadow: '0 4px 16px #13283e55', cursor: 'pointer'
            });
            doc.body.appendChild(installButton);
            let installEvent;
            window.parent.addEventListener('beforeinstallprompt', event => {
              event.preventDefault(); installEvent = event; installButton.style.display = 'block';
            });
            installButton.addEventListener('click', async () => {
              if (!installEvent) return;
              installEvent.prompt();
              await installEvent.userChoice;
              installEvent = null; installButton.style.display = 'none';
            });
            window.parent.addEventListener('appinstalled', () => { installButton.style.display = 'none'; });
          } catch (error) {
            // Les instructions manuelles restent disponibles si le navigateur
            // interdit l'accès au document parent.
          }
        })();
        </script>"""
    if hasattr(st, "iframe"):
        st.iframe(html, height=1)
    else:
        components.html(html, height=0, scrolling=False)
