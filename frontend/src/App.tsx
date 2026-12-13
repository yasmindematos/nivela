import { useEffect, useState, type FormEvent } from 'react'
import { createStudent, listStudents, type CefrLevel, type Student } from './api'

const LEVELS: CefrLevel[] = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2']

export default function App() {
  // Estado: dados que, quando mudam, fazem a tela redesenhar
  const [students, setStudents] = useState<Student[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  const [name, setName] = useState('')
  const [nameError, setNameError] = useState<string | null>(null)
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
    if (!name.trim()) {
      // Erro em texto, junto do campo (WCAG 3.3.1), em vez de recusar em silêncio
      setNameError('Informe o nome do aluno.')
      return
    }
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
      setNameError(null)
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
        <form onSubmit={handleSubmit} className="form" noValidate>
          <div className="field">
            <label htmlFor="student-name">Nome (obrigatório)</label>
            <input
              id="student-name"
              value={name}
              onChange={(e) => {
                setName(e.target.value)
                setNameError(null)
              }}
              aria-invalid={nameError ? true : undefined}
              aria-describedby={nameError ? 'student-name-error' : undefined}
            />
            {nameError && (
              <p id="student-name-error" className="field-error">
                {nameError}
              </p>
            )}
          </div>
          <div className="field">
            <label htmlFor="student-language">Idioma</label>
            <input
              id="student-language"
              value={language}
              onChange={(e) => setLanguage(e.target.value)}
              placeholder="Ex.: Inglês"
            />
          </div>
          <div className="field">
            <label htmlFor="student-level">Nível</label>
            <select
              id="student-level"
              value={level}
              onChange={(e) => setLevel(e.target.value as CefrLevel | '')}
            >
              <option value="">Não informado</option>
              {LEVELS.map((l) => (
                <option key={l} value={l}>
                  {l}
                </option>
              ))}
            </select>
          </div>
          <button type="submit" className="btn btn-primary">
            Salvar aluno
          </button>
        </form>
      </section>

      <section className="card">
        <h2>Alunos ({students.length})</h2>
        {error && <p role="alert" className="error">{error}</p>}
        {loading ? (
          <p role="status">Carregando alunos…</p>
        ) : students.length === 0 ? (
          <p className="empty">Nenhum aluno ainda. Cadastre o primeiro acima.</p>
        ) : (
          <table>
            <thead>
              <tr>
                <th scope="col">Nome</th>
                <th scope="col">Idioma</th>
                <th scope="col">Nível</th>
              </tr>
            </thead>
            <tbody>
              {students.map((s) => (
                <tr key={s.id}>
                  <th scope="row">{s.name}</th>
                  <td>{s.language ?? '—'}</td>
                  <td>
                    {/* Selo de nível: a cor escurece conforme o aluno avança */}
                    {s.level ? <span className={`level level-${s.level}`}>{s.level}</span> : '—'}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </section>
    </main>
  )
}
