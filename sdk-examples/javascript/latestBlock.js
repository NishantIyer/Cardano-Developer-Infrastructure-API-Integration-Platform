// Phase 2 SDK example (JavaScript)
// Demonstrates how a client would query the gateway for latest block data.

async function getLatestBlock() {
  const response = await fetch('http://localhost:8080/api/v1/blocks/latest')
  const payload = await response.json()
  console.log(payload)
}

getLatestBlock()
