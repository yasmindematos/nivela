import { useEffect, useState, type FormEvent } from 'react'
import { createStudent, listStudents, type CefrLevel, type Student } from './api'

const LEVELS: CefrLevel[] = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2']

export default function App() {
  // Estado: dados que, quando mudam, fazem a tela redesenhar
  const [students, setStudents] = useState<Student[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  const [name, setName] = useState('')
  const [language, setLanguage] = useState('')
  const [level, setLevel] = useState<CefrLevel | ''>('')

  // useEffect com [] roda uma vez, quando a tela abre
  useEffect(() => {
    listStudents()
      .then(setStudents)
      .catch((e: Error) => setError(e.message))
      .finally(() => setLoading(false))
  }, [])

  async function handleSubmit(event: FormEvent) {
    event.preventDefault() // impede o navegador de recarregar a página
    if (!name.trim()) return
    try {
      const created = await createStudent({
        name: name.trim(),
        language: language.trim() || undefined,
        level: level || undefined,
      })
      setStudents((current) =>
        [...current, created].sort((a, b) => a.name.localeCompare(b.name)),
      )
      setName('')
      setLanguage('')
      setLevel('')
      setError(null)
    } catch (e) {
      setError((e as Error).message)
    }
  }

  return (
    <main className="container">
      <header>
        <h1>Nivela</h1>
        <p className="subtitle">Cada aluno, um nível acima.</p>
      </header>

      <section className="card">
        <h2>Novo aluno</h2>
        <form onSubmit={handleSubmit} className="form">
          <label>
            Nome *
            <input value={name} onChange={(e) => setName(e.target.value)} required />
          </label>
          <label>
            Idioma
            <input
              value={language}
              onChange={(e) => setLanguage(e.target.value)}
              placeholder="Inglês"
            />
          </label>
          <label>
            Nível
            <select value={level} onChange={(e) => setLevel(e.target.value as CefrLevel | '')}>
              <option value="">Não informado</option>
              {LEVELS.map((l) => (
                <option key={l} value={l}>
                  {l}
                </option>
              ))}
            </select>
          </label>
          <button type="submit">Cadastrar</button>
        </form>
      </section>

      <section className="card">
        <h2>Alunos ({students.length})</h2>
        {error && <p role="alert" className="error">{error}</p>}
        {loading ? (
          <p>Carregando...</p>
        ) : students.length === 0 ? (
          <p className="empty">Nenhum aluno ainda. Cadastre o primeiro acima.</p>
        ) : (
          <table>
            <thead>
              <tr>
                <th>Nome</th>
                <th>Idioma</th>
                <th>Nível</th>
              </tr>
            </thead>
            <tbody>
              {students.map((s) => (
                <tr key={s.id}>
                  <td>{s.name}</td>
                  <td>{s.language ?? '—'}</td>
                  <td>{s.level ?? '—'}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </section>
    </main>
  )
}
