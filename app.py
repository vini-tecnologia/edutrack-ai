import streamlit as st

# Configuração da página

# Título da aba do navegador
st.set_page_config(page_title='EduTrack AI', page_icon='📚')

# Título principal
st.title('📚 Edutrack AI')

st.sidebar.header('Menu')
opcoes_menu = st.sidebar.radio('Navegar', ['Dashboard',
                                           'Disciplinas',
                                           'Tarefas'])

# Conteúdo dinâmico

if opcoes_menu == 'Dashboard':
    st.write('Bem-vindo ao seu assistente acadêmico!')
    st.info('Conecte ao Xano para ver seus dados reais.')

    # Exemplo de métrica visual
    col1, col2 = st.columns(2)
    col1.metric('Disciplinas ativas', '0')
    col2.metric('Tarefas pendentes', '0')

elif opcoes_menu == 'Disciplinas':
    st.subheader('Minhas disciplinas')
    st.write('Aqui listaremos as disciplinas cadastradas no backend.')

else:
    st.subheader('Gerenciamento de tarefas')
    st.checkbox('Exemplo: Estudar Python')
    st.checkbox('Exemplo: Estudar streamlit')