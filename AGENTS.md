# Nuvio Smart Picks UI updates

For every change or upstream update, inspect the corresponding implementation in https://github.com/luqmanfadlli/NuvioMobile-Enhanced first. Reuse its actual screen structure, components, icons, spacing, typography, placement and interaction patterns. Record the source revision and any necessary adaptations in release/iptv/enhanced-tv-inventory.md. Compare against supplied recordings and test empty, populated and disconnected states. Preserve attribution and license notices.

Integrate Smart Picks features into those patterns. Preserve Live TV, Sports, offline playback and profile controls. Avoid generic replacement dialogs. Keep modern player controls compatible with both libmpv and ExoPlayer. Use native D-pad focus and labels on Fire TV. Keep Enhanced Glass code, settings and effects exclusive to mobile, including during future upstream updates.

Before continuing, read [HANDOFF.md](HANDOFF.md). Verify live GitHub state and update the handoff and [history](HISTORY.md) after each batch. Keep device evidence separate from CI results.
