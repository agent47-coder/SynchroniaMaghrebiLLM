import React from 'react'
import ReactDOM from 'react-dom/client'
import { WagmiProvider } from 'wagmi'
import { RainbowKitProvider, darkTheme } from '@rainbow-me/rainbowkit'
import '@rainbow-me/rainbowkit/styles.css'
import { config as localConfig } from './lib/wagmi'
import App from './App'

const config = localConfig

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <WagmiProvider config={config}>
      <RainbowKitProvider theme={darkTheme({ accentColor: '#00ff88' })}>
        <App />
      </RainbowKitProvider>
    </WagmiProvider>
  </React.StrictMode>
)
